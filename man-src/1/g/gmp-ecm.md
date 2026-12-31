---

title: "gmp-ecm(1)"
name: "gmp-ecm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmp-ecm/"
description: "ecm – integer factorization using ECM, P-1 or P+1"
---

<p>ecm – integer factorization using ECM, P-1 or P+1</p> <h2>SYNOPSIS</h2>
<pre><code>ecm [options] B1 [B2min-B2max | B2]</code></pre><h2>DESCRIPTION</h2>
<p>ecm is an integer factoring program using the Elliptic Curve Method (ECM), the P-1 method, or the P+1 method. The following sections describe parameters relevant to these algorithms.</p> <h2>STEP 1 AND STEP 2 BOUND PARAMETERS</h2>
<p><b></b><i>B1</i></p>
<p><i>B1</i> is the step 1 bound. It is a mandatory parameter. It can be given either in integer format (for example 3000000) or in floating-point format (3000000.0 or 3e6). The largest possible <i>B1</i> value is 9007199254740996 for P-1, and ULONG_MAX or 9007199254740996 (whichever is smaller) for ECM and P+1. All primes 2 &lt;= p &lt;= <i>B1</i> are processed in step 1.</p>
<p><b></b><i>B2</i></p>
<p><i>B2</i> is the step 2 bound. It is optional: if omitted, a default value is computed from <i>B1</i>, which should be close to optimal. Like <i>B1</i>, it can be given either in integer or in floating-point format. The largest possible value of <i>B2</i> is approximately 9e23, but depends on the number of blocks <i>k</i> if you specify the <b>-k</b> option. All primes <i>B1</i> &lt;= p &lt;= <i>B2</i> are processed in step 2. If <i>B2</i> &lt; <i>B1</i>, no step 2 is performed.</p>
<p><b></b><i>B2min</i><b>-</b><b></b><i>B2max</i></p>
<p>alternatively one may use the <i>B2min</i>-<i>B2max</i> form, which means that all primes <i>B2min</i> &lt;= p &lt;= <i>B2max</i> should be processed. Thus specifying <i>B2</i> only corresponds to <i>B1</i>-<i>B2</i>. The values of <i>B2min</i> and <i>B2max</i> may be arbitrarily large, but their difference must not exceed approximately 9e23, subject to the number of blocks <i>k</i>.</p> <h2>FACTORING METHOD</h2>
<p><b>-pm1</b></p>
<p>Perform P-1 instead of the default method (ECM).</p>
<p><b>-pp1</b></p>
<p>Perform P+1 instead of the default method (ECM).</p> <h2>GROUP AND INITIAL POINT PARAMETERS</h2>
<p><b>-x0 </b><b></b><i>x</i></p>
<p>[ECM, P-1, P+1] Use <i>x</i> (arbitrary-precision integer or rational) as initial point. For example, <b>-x0 1/3</b> is valid. If not given, <i>x</i> is generated from the sigma value for ECM, or at random for P-1 and P+1.</p>
<p><b>-sigma </b><b></b><i>s</i></p>
<p>[ECM] Use <i>s</i> (arbitrary-precision integer) as curve generator. If omitted, <i>s</i> is generated at random.</p>
<p><b>-A </b><b></b><i>a</i></p>
<p>[ECM] Use <i>a</i> (arbitrary-precision integer) as curve parameter. If omitted, is it generated from the sigma value.</p>
<p><b>-go </b><b></b><i>val</i></p>
<p>[ECM, P-1, P+1] Multiply the initial point by <i>val</i>, which can any valid expression, possibly containing the special character N as place holder for the current input number. Example:</p> <pre>ecm -pp1 -go &quot;N^2-1&quot; 1e6 &lt; composite2000</pre>  <h2>STEP 2 PARAMETERS</h2>
<p><b>-k </b><b></b><i>k</i></p>
<p>[ECM, P-1, P+1] Perform <i>k</i> blocks in step 2. For a given <i>B2</i> value, increasing <i>k</i> decreases the memory usage of step 2, at the expense of more cpu time.</p>
<p><b>-treefile </b><b></b><i>file</i></p>
<p>Stores some tables of data in disk files to reduce the amount of memory occupied in step 2, at the expense of disk I/O. Data will be written to files <i>file</i>.1, <i>file</i>.2 etc. Does not work with fast stage 2 for P+1 and P-1.</p>
<p><b>-power </b><b></b><i>n</i></p>
<p>[ECM] Use x^<i>n</i> for Brent-Suyama's extension (<b>-power 1</b> disables Brent-Suyama's extension). The default polynomial is chosen depending on the method and B2.</p>
<p><b>-dickson </b><b></b><i>n</i></p>
<p>[ECM] Use degree-<i>n</i> Dickson's polynomial for Brent-Suyama's extension.</p>
<p><b>-maxmem </b><b></b><i>n</i></p>
<p>Use at most <i>n</i> megabytes of memory in stage 2.</p>
<p><b>-ntt</b>, <b>-no-ntt</b></p>
<p>Enable or disable the Number-Theoretic Transform code for polynomial arithmetic in stage 2. With NTT, dF is chosen to be a power of 2, and is limited by the number suitable primes that fit in a machine word (which is a limitation only on 32 bit systems). The -no-ntt variant uses more memory, but is faster than NTT with large input numbers. By default, NTT is used for P-1, P+1 and for ECM on numbers of size at most 30 machine words.</p> <h2>OUTPUT</h2>
<p><b>-q</b></p>
<p>Quiet mode. Found factorizations are printed on standard output, with factors separated by white spaces, one line per input number (if no factor was found, the input number is simply copied).</p>
<p><b>-v</b></p>
<p>Verbose mode. More information is printed, more <b>-v</b> options increase verbosity. With one <b>-v</b>, the kind of modular multiplication used, initial x0 value, step 2 parameters and progress, and expected curves and time to find factors of different sizes for ECM are printed. With <b>-v -v</b>, the A value for ECM and residues at the end of step 1 and step 2 are printed. More <b>-v</b> print internal data for debugging.</p>
<p><b>-timestamp</b></p>
<p>Print a time stamp whenever a new ECM curve or P+1 or P-1 run is processed.</p> <h2>MODULAR ARITHMETIC OPTIONS</h2>
<p>Several algorithms are available for modular multiplication. The program tries to find the best one for each input; one can force a given method with the following options.</p>
<p><b>-mpzmod</b></p>
<p>Use GMP's mpz_mod function (sub-quadratic for large inputs, but induces some overhead for small ones).</p>
<p><b>-modmuln</b></p>
<p>Use Montgomery's multiplication (quadratic version). Usually best method for small input.</p>
<p><b>-redc</b></p>
<p>Use Montgomery's multiplication (sub-quadratic version). Theoretically optimal for large input.</p>
<p><b>-nobase2</b></p>
<p>Disable special base-2 code (which is used when the input number is a large factor of 2^n+1 or 2^n-1, see <b>-v</b>).</p>
<p><b>-base2</b> <i>n</i></p>
<p>Force use of special base-2 code, input number must divide 2^<i>n</i>+1 if <i>n</i> &gt; 0, or 2^|<i>n</i>|-1 if <i>n</i> &lt; 0.</p> <h2>FILE I/O</h2>
<p>The following options enable one to perform step 1 and step 2 separately, either on different machines, at different times, or using different software (in particular, George Woltman's Prime95/mprime program can produce step 1 output suitable for resuming with GMP-ECM). It can also be useful to split step 2 into several runs, using the <i>B2min-B2max</i> option.</p>
<p><b>-inp </b><b></b><i>file</i></p>
<p>Take input from file <i>file</i> instead of from standard input.</p>
<p><b>-save </b><b></b><i>file</i></p>
<p>Save result of step 1 in <i>file</i>. If <i>file</i> exists, an error is raised. Example: to perform only step 1 with <i>B1</i>=1000000 on the composite number in the file &quot;c155&quot; and save its result in file &quot;foo&quot;, use</p> <pre>ecm -save foo 1e6 1 &lt; c155</pre>  <p><b>-savea </b><b></b><i>file</i></p>
<p>Like <b>-save</b>, but appends to existing files.</p>
<p><b>-resume </b><b></b><i>file</i></p>
<p>Resume residues from <i>file</i>, reads from standard input if <i>file</i> is &quot;-&quot;. Example: to perform step 2 following the above step 1 computation, use</p> <pre>ecm -resume foo 1e6</pre>  <p><b>-chkpoint </b><b></b><i>file</i></p>
<p>Periodically write the current residue in stage 1 to <i>file</i>. In case of a power failure, etc., the computation can be continued with the <b>-resume</b> option.</p> <pre>ecm -chkpnt foo -pm1 1e10 &lt; largenumber.txt </pre>  <h2>LOOP MODE</h2>
<p>The “loop mode” (option <b>-c </b><b></b><i>n</i>) enables one to run several curves on each input number. The following options control its behavior.</p>
<p><b>-c </b><b></b><i>n</i></p>
<p>Perform <i>n</i> runs on each input number (default is one). This option is mainly useful for P+1 (for example with <i>n</i>=3) or for ECM, where <i>n</i> could be set to the expected number of curves to find a d-digit factor with a given step 1 bound. This option is incompatible with <b>-resume, -sigma, -x0</b>. Giving <b>-c 0</b> produces an infinite loop until a factor is found.</p>
<p><b>-one</b></p>
<p>In loop mode, stop when a factor is found; the default is to continue until the cofactor is prime or the specified number of runs are done.</p>
<p><b>-b</b></p>
<p>Breadth-first processing: in loop mode, run one curve for each input number, then a second curve for each one, and so on. This is the default mode with <b>-inp</b>.</p>
<p><b>-d</b></p>
<p>Depth-first processing: in loop mode, run <i>n</i> curves for the first number, then <i>n</i> curves for the second one and so on. This is the default mode with standard input.</p>
<p><b>-ve </b><b></b><i>n</i></p>
<p>In loop mode, in the second and following runs, output only expressions that have at most <i>n</i> characters. Default is <b>-ve 0</b>.</p>
<p><b>-i </b><b></b><i>n</i></p>
<p>In loop mode, increment <i>B1</i> by <i>n</i> after each curve.</p> <h2>SHELL COMMAND EXECUTION</h2>
<p>These optins allow for executing shell commands to supplement functionality to GMP-ECM.</p>
<p><b>-prpcmd </b><b></b><i>cmd</i></p>
<p>Execute command <i>cmd</i> to test primality if factors and cofactors instead of GMP-ECM's own functions. The number to test is passed via stdin. An exit code of 0 is interpreted as “probably prime”, a non-zero exit code as “composite”.</p>
<p><b>-faccmd </b><b></b><i>cmd</i></p>
<p>Executes command <i>cmd</i> whenever a factor is found by P-1, P+1 or ECM. The input number, factor and cofactor are passed via stdin, each on a line. This could be used i.e. to mail new factors automatically:</p> <pre>ecm -faccmd 'mail -s “$HOSTNAME found a factor”
                me@myaddress.com' 11e6 &lt; cunningham.in</pre>  <p><b>-idlecmd </b><b></b><i>cmd</i></p>
<p>Executes command <i>cmd</i> before each ECM curve, P-1 or P+1 attempt on a number is started. If the exit status of <i>cmd</i> is non-zero, GMP-ECM terminates immediately, otherwise it continues normally. GMP-ECM is stopped while <i>cmd</i> runs, offering a way for letting GMP-ECM sleep for example while the system is otherwise busy.</p> <h2>MISCELLANEOUS</h2>
<p><b>-n</b></p>
<p>Run the program in “nice” mode (below normal priority).</p>
<p><b>-nn</b></p>
<p>Run the program in “very nice” mode (idle priority).</p>
<p><b>-B2scale </b><b></b><i>f</i></p>
<p>Multiply the default step 2 bound <i>B2</i> by the floating-point value <i>f</i>. Example: <b>-B2scale 0.5</b> divides the default <i>B2</i> by 2.</p>
<p><b>-stage1time </b><b></b><i>n</i></p>
<p>Add <i>n</i> seconds to stage 1 time. This is useful to get correct expected time with <i>-v</i> if part of stage 1 was done in another run.</p>
<p><b>-cofdec</b></p>
<p>Force cofactor output in decimal (even if expressions are used).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a short description of ecm usage, parameters and command line options.</p>
<p><b>-printconfig</b></p>
<p>Prints configuration parameters used for the compilation and exits.</p> <h2>INPUT SYNTAX</h2>
<p>The input numbers can have several forms:</p>
<p>Raw decimal numbers like 123456789.</p>
<p>Comments can be placed in the file: everything after “//” is ignored, up to the end of line.</p>
<p>Line continuation. If a line ends with a backslash character “\”, it is considered to continue on the next line.</p>
<p>Common arithmetic expressions can be used. Example: <i>3*5+(2+7)^10</i>.</p>
<p>Factorial: example <i>53!</i>.</p>
<p>Multi-factorial: example <i>15!3</i> means 15*12*9*6*3.</p>
<p>Primorial: example <i>11#</i> means 2*3*5*7*11.</p>
<p>Reduced primorial: example <i>17#5</i> means 5*7*11*13*17.</p>
<p>Functions:</p>
<p>GCD(a,b): Greatest common divisor</p>
<p>example GCD(120,28) = 4</p>
<p>Phi(n,x): n-th Cyclotomic Polynomial evaluated at x</p>
<p>example Phi(3,5) = 1 + x + x^2 = 31</p> <h2>EXIT STATUS</h2>
<p>The exit status reflects the result of the last ECM curve or P-1/P+1 attempt the program performed. Individual bits signify particular events, specifically:</p>
<p>Bit 0</p>
<p>0 if normal program termination, 1 if error occurred</p>
<p>Bit 1</p>
<p>0 if no proper factor was found, 1 otherwise</p>
<p>Bit 2</p>
<p>0 if factor is composite, 1 if factor is a probable prime</p>
<p>Bit 3</p>
<p>0 if cofactor is composite, 1 if cofactor is a probable prime</p>
<p>Thus, the following exit status values may occur:</p>
<p>0</p>
<p>Normal program termination, no factor found</p>
<p>1</p>
<p>Error</p>
<p>2</p>
<p>Composite factor found, cofactor is composite</p>
<p>6</p>
<p>Probable prime factor found, cofactor is composite</p>
<p>8</p>
<p>Input number found</p>
<p>10</p>
<p>Composite factor found, cofactor is a probable prime</p>
<p>14</p>
<p>Probable prime factor found, cofactor is a probable prime</p> <h2>BUGS</h2>
<p>Report bugs on &lt;https://gitlab.inria.fr/zimmerma/ecm/&gt;.</p> <h2>AUTHORS</h2>
<p>Pierrick Gaudry &lt;gaudry at lix dot polytechnique dot fr&gt; contributed efficient assembly code for combined mul/redc;</p>
<p>Jim Fougeron &lt;jfoug at cox dot net&gt; contributed the expression parser and several command-line options;</p>
<p>Laurent Fousse &lt;laurent at komite dot net&gt; contributed the middle product code, the autoconf/automake tools, and is the maintainer of the Debian package;</p>
<p>Alexander Kruppa &lt;(lastname)al@loria.fr&gt; contributed estimates for probability of success for ECM, the new P+1 and P-1 stage 2 (with P.-L. Montgomery), new AMD64 asm mulredc code, and some other things;</p>
<p>Dave Newman &lt;david.(lastname)@jesus.ox.ac.uk&gt; contributed the Kronecker-Schoenhage and NTT multiplication code;</p>
<p>Jason S. Papadopoulos contributed a speedup of the NTT code</p>
<p>Paul Zimmermann &lt;zimmerma at loria dot fr&gt; is the author of the first version of the program and chief maintainer of GMP-ECM.</p>
<p>Note: email addresses have been obscured, the required substitutions should be obvious.</p>
