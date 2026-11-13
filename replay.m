% Regenerate the numeric columns of the supplement of Yang et al. (2023), PeerJ 11, e16012, and
% compare every cell with the published value. Runs in MATLAB and in GNU Octave.
%
% Recipe (one session; every column is mean + SD*randn(n,1) rounded to the printed precision, where
% mean and SD are the "mean ± SD" printed in Table 1 and Table 2 for that column and group):
%   rng(0);
%   Observers (n = 52):  Age 0-51, Gestational age 52-103, Height 104-155, Weight 156-207,
%       Number of pregnancies 208-259, Operation time 260-311   (draw positions, 0-based)
%   randn(104,1);        % draws 312-415: matched to no column
%   Control group (n = 68): Age 416, Gestational age 484, Height 552, Weight 620,
%       Number of pregnancies 688, Operation time 756, PF muscle potential 824, PF dysfunction 892
%   Observers again:     PF muscle potential 960-1011, PF dysfunction score 1012-1063
% Octave's randn uses a different transform from MATLAB's, so under Octave the values are read from
% matlab_randn_seed0.csv (exported from MATLAB R2026b). Five Control group Gestational age cells
% (Number 14, 24, 26, 38, 47) are not claimed.

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(1200, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv values 1-1200: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(0); randn';
end

rnd = @(x, d) floor(x * 10^d + 0.5) / 10^d;

% column in the CSV, then per group: start (0-based), mean, SD, decimals
names = {'Age (years)', 'Gestational age (weeks)', 'Height (cm)', 'Weight (kg)', 'Number of pregnancies', ...
         'Operation time (min)', 'Pelvic floor muscle potential', 'Pelvic floor dysfunction score'};
csvcol = [2 3 4 5 6 7 10 11];
dec = [0 0 1 2 0 0 0 0];
obs = [   0  28.28   2.42;  52  39.15  1.28; 104 158.43 7.21; 156  56.12 6.73; 208  2.50  0.31; 260  86.58 28.01; 960 24.54 2.36; 1012 34.64 4.22];
ctl = [ 416  28.16   2.38; 484  38.87  1.39; 552 159.43 7.12; 620  58.32 6.32; 688  2.55  0.37; 756  84.26 26.35; 824 20.03 2.28;  892 42.35 4.46];
files = {'observers.csv', 'control_group.csv'};
pars = {obs, ctl};
unclaimed_no = [14 24 26 38 47];     % Control group, Gestational age (weeks)

total = 0; ok = 0; badu = [];
for g = 1:2
  fid = fopen(files{g}, 'r');
  fgetl(fid);
  P = zeros(0, 11);
  while true
    ln = fgetl(fid);
    if ~ischar(ln), break; end
    f = strsplit(ln, ',');
    P(end + 1, :) = str2double(f(1:11));
  end
  fclose(fid);
  n = size(P, 1);
  for k = 1:8
    s = pars{g}(k, 1); m = pars{g}(k, 2); sd = pars{g}(k, 3);
    gen = rnd(m + sd * z(s + 1:s + n), dec(k));
    match = abs(gen - P(:, csvcol(k))) < 1e-9;
    claimed = true(n, 1);
    if g == 2 && k == 2
      claimed(unclaimed_no) = false;
      badu = P(~match, 1)';
    end
    total = total + nnz(claimed);
    ok = ok + nnz(match(claimed));
    fprintf('%-14s %-32s draws %4d-%4d: %d of %d\n', strrep(files{g}, '.csv', ''), names{k}, s, s + n - 1, nnz(match(claimed)), nnz(claimed));
  end
end
fprintf('(%s)\n', src);
fprintf('Control group Gestational age cells that differ (Number): %s\n', mat2str(badu));
fprintf('\n%d of %d claimed cells reproduced at the printed precision (5 Control group Gestational age cells not claimed).\n', ok, total);
