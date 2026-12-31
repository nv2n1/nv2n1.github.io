---

title: "ragrep(1)"
name: "ragrep"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ragrep/"
description: "ragrep – grep argus(8) user captured data."
---

<p><b>ragrep</b> - grep <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> user captured data.</p> <h2>SYNOPSIS</h2>
<pre><code>ragrep [options] -e pattern [raoptions] [-- filter-expression]
ragrep [options] -f file [raoptions] [- filter-expression]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ragrep</b> reads <b>argus</b> data from an <i>argus-data</i> source, greps the records based on the regexp specified on the command line, and outputs a valid <i>argus-stream</i>.</p>
<p>Ragrep works only on the fields for user captured data. Argus must be started with the configration option <b>ARGUS_CAPTURE_DATA_LEN</b> set to a value greater than 0, to have these data captured. See <b><a href="/docs/linux/man/5-argus-conf/">argus.conf</a>(5)</b> for detail.</p>
<p>Ragrep is based on GNU <b><a href="/docs/linux/man/1-grep/">grep</a>(1)</b>, so the <i>regexp</i> syntax is the same as for <b><a href="/docs/linux/man/1-grep/">grep</a>(1)</b>.</p> <h2>OPTIONS</h2>
<p>Ragrep, like all ra based clients, supports a number of <b>ra options</b> including filtering of input argus records through a terminating filter expression. See <b><a href="/docs/linux/man/1-ra/">ra</a>(1)</b> for a complete description of <b>ra options</b>. <b><a href="/docs/linux/man/1-ragrep/">ragrep</a>(1)</b> specific options are:</p>

<dl> 
<dt><b>-c</b></dt> 
<dd>Suppress normal output; instead print a count of matching lines for each input file. With the <b>-v</b>, <b>--invert-match</b> option (see below), count non-matching lines.  </dd> 
<dt><b>-e &lt;regex&gt;</b></dt> 
<dd>Match regular expression in flow user data fields. Prepend the regex with either &quot;s:&quot; or &quot;d:&quot; to limit the match to either the source or destination user data fields. Examples include: <pre>   &quot;^SSH-&quot;           - Look for ssh connections on any port.
   &quot;s:^GET&quot;          - Look for HTTP GET requests in the source buffer.
   &quot;d:^HTTP.*Unauth&quot; - Find unauthorized http response.
    </pre> </dd> 
<dt><b>-f</b><i> FILE</i><b></b></dt> 
<dd>Obtain patterns from <i>FILE</i>, one per line. The empty file contains zero patterns, and therefore matches nothing.  </dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case distinctions in both the <i>PATTERN</i> and the input files.  </dd> 
<dt><b>-L</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which no output would normally have been printed. The scanning will stop on the first match.  </dd> 
<dt><b>-l</b></dt> 
<dd>Suppress normal output; instead print the name of each input file from which output would normally have been printed. The scanning will stop on the first match.  </dd> 
<dt><b>-q</b></dt> 
<dd>Quiet; do not write anything to standard output. Exit immediately with zero status if any match is found, even if an error was detected.  </dd> 
<dt><b>-R</b></dt> 
<dd>Read all files under each directory, recursively; this is equivalent to the <b>-d recurse</b> option.  </dd> 
<dt><b>-v</b></dt> 
<dd>Reverse the expression matching logic.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Normally, exit status is 0 if selected records are found and 1 otherwise. But the exit status is 2 if an error occurred, unless the <b>-q</b> option is used and a selected line is found.</p>

 <h2>INVOCATION</h2>
<p>A sample invocation of <b><a href="/docs/linux/man/1-ragrep/">ragrep</a>(1)</b>. This call reads <b><a href="/docs/linux/man/8-argus/">argus</a>(8)</b> data from <b>inputfile</b> and greps all http transactions that generated a &quot;404 Not Found&quot; error.</p>

<dl> 
<dt><b>ragrep</b> -r inputfile -e &quot;HTTP.*404&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ra/">ra</a>(1),</b> <b><a href="/docs/linux/man/5-rarc/">rarc</a>(5),</b> <b><a href="/docs/linux/man/8-argus/">argus</a>(8),</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2024 QoSient. All rights reserved.</p> <h2>AUTHORS</h2>
<pre>Carter Bullard (carter@qosient.com).</pre>
