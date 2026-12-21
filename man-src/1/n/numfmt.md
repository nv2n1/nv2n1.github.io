---

title: "numfmt(1)"
name: "numfmt"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numfmt/"
description: "numfmt – Convert numbers from/to human-readable strings"
---

<p>numfmt – Convert numbers from/to human-readable strings</p> <h2>SYNOPSIS</h2>
<pre><code>numfmt [OPTION]... [NUMBER]...</code></pre><h2>DESCRIPTION</h2>
<p>Reformat NUMBER(s), or the numbers from standard input if none are specified.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>print warnings about invalid input</dd> 
<dt><b>-d, --delimiter=X</b></dt> 
<dd>use X instead of whitespace for field delimiter</dd> 
<dt><b>--field=FIELDS</b></dt> 
<dd>replace the numbers in these input fields (default=1); see FIELDS below for details</dd> 
<dt><b>--format=FORMAT</b></dt> 
<dd>use printf style floating-point FORMAT; see FORMAT below for details</dd> 
<dt><b>--from=UNIT</b></dt> 
<dd>auto-scale input numbers to UNITs; default is 'none'; see UNIT below for details</dd> 
<dt><b>--from-unit=N</b></dt> 
<dd>specify the input unit size (instead of the default 1)</dd> 
<dt><b>--grouping</b></dt> 
<dd>use locale-defined grouping of digits, e.g. 1,000,000. This has no effect in the C/POSIX locale</dd> 
<dt><b>--header[=N]</b></dt> 
<dd>print (without converting) the first N header lines; N defaults to 1 if not specified</dd> 
<dt><b>--invalid=MODE</b></dt> 
<dd>failure mode for invalid numbers; MODE can be: abort (default), fail, warn, ignore</dd> 
<dt><b>--padding=N</b></dt> 
<dd>pad the output to N characters; positive N will right-align, negative N will left-align; padding is ignored if the output is wider than N; the default is to automatically pad if a whitespace is found</dd> 
<dt><b>--round=METHOD</b></dt> 
<dd>use METHOD for rounding when scaling; METHOD can be: up, down, from-zero (default), towards-zero, nearest</dd> 
<dt><b>--suffix=SUFFIX</b></dt> 
<dd>add SUFFIX to output numbers, and accept an optional SUFFIX in input numbers</dd> 
<dt><b>--unit-separator=SEP</b></dt> 
<dd>insert SEP between number and unit on output, and accept an optional SEP in input numbers</dd> 
<dt><b>--to=UNIT</b></dt> 
<dd>auto-scale output numbers to UNITs; see UNIT below</dd> 
<dt><b>--to-unit=N</b></dt> 
<dd>the output unit size (instead of the default 1)</dd> 
<dt><b>-z, --zero-terminated</b></dt> 
<dd>line delimiter is NUL, not newline</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>UNIT options:</h3>
<dl> 
<dt>none</dt> 
<dd>no auto-scaling is done; suffixes will trigger an error</dd> 
<dt>auto</dt> 
<dd>accept optional single/two letter suffix: 1K = 1000, 1k = 1000, 1Ki = 1024, 1M = 1000000, 1Mi = 1048576,</dd> 
<dt>si</dt> 
<dd>accept optional single letter suffix: 1k = 1000, 1K = 1000, 1M = 1000000, ...</dd> 
<dt>iec</dt> 
<dd>accept optional single letter suffix: 1K = 1024, 1k = 1024, 1M = 1048576, ...</dd> 
<dt>iec-i</dt> 
<dd>accept optional two-letter suffix: 1Ki = 1024, 1ki = 1024, 1Mi = 1048576, ...</dd>
</dl> <h3>FIELDS supports <b><a href="/docs/linux/man/1-cut/">cut</a></b>(1) style field ranges:</h3>
<dl> 
<dt>N</dt> 
<dd>N'th field, counted from 1</dd> 
<dt>N-</dt> 
<dd>from N'th field, to end of line</dd> 
<dt>N-M</dt> 
<dd>from N'th to M'th field (inclusive)</dd> 
<dt><b>-M</b></dt> 
<dd>from first to M'th field (inclusive)</dd> 
<dt>-</dt> 
<dd>all fields</dd>
</dl>
<p>Multiple fields/ranges can be separated with commas</p>
<p>FORMAT must be suitable for printing one floating-point argument '%f'. Optional quote (%'f) will enable <b>--grouping</b> (if supported by current locale). Optional width value (%10f) will pad output. Optional zero (%010f) width will zero pad the number. Optional negative values (%-10f) will left align. Optional precision (%.1f) will override the input determined precision.</p>
<p>Exit status is 0 if all input numbers were successfully converted. By default, numfmt will stop at the first conversion error with exit status 2. With <b>--invalid</b>=<i>'fail'</i> a warning is printed for each conversion error and the exit status is 2. With <b>--invalid</b>=<i>'warn'</i> each conversion error is diagnosed, but the exit status is 0. With <b>--invalid</b>=<i>'ignore'</i> conversion errors are not diagnosed and the exit status is 0.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ numfmt --to=si 1000</dd> 
 
<dd>-&gt; &quot;1.0k&quot;</dd> 
 
<dd>$ numfmt --to=iec 2048</dd> 
 
<dd>-&gt; &quot;2.0K&quot;</dd> 
 
<dd>$ numfmt --to=iec-i 4096</dd> 
 
<dd>-&gt; &quot;4.0Ki&quot;</dd> 
 
<dd>$ echo 1K | numfmt --from=si</dd> 
 
<dd>-&gt; &quot;1000&quot;</dd> 
 
<dd>$ echo 1K | numfmt --from=iec</dd> 
 
<dd>-&gt; &quot;1024&quot;</dd> 
 
<dd>$ df -B1 | numfmt --header --field 2-4 --to=si <br/> $ ls -l | numfmt --header --field 5 --to=iec <br/> $ ls -lh | numfmt --header --field 5 --from=iec --padding=10 <br/> $ ls -lh | numfmt --header --field 5 --from=iec --format %10f</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Assaf Gordon.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/numfmt&gt; <br/> or available locally via: info '(coreutils) numfmt invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
