---
title: "apt-cudf(1)"
name: "apt-cudf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apt-cudf/"
description: "apt-cudf – CUDF solver integration for APT"
---

<p>apt-cudf – CUDF solver integration for APT</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>solvername</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>apt-cudf translates back and forth among a CUDF-based dependency solver and the protocol used by APT to talk with external dependency solvers. apt-cudf therefore allows one to use any CUDF solver as an external solver for APT.</p>
<p>apt-cudf relies on its &quot;argv[0]&quot; name to find the CUDF solver to invoke. In common setups, you should have a CUDF solver specification file under <i>/usr/share/cudf/solvers/</i> for each installed CUDF solver. To use one such solver with APT, you should create a symbolic link pointing to <i>/usr/bin/apt-cudf</i> under <i>/usr/lib/apt/solvers/</i> and call it with the name of the CUDF solver you want to use.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Print debugging information during operation. Can be repeated.</dd> 
<dt>-h</dt> 
 
<dt>--help</dt> 
<dd>Show usage information and exit.</dd> 
<dt>--version</dt> 
<dd>Show program's version and exit.</dd> 
<dt>--dump</dt> 
<dd>Dump the cudf universe and solution</dd> 
<dt>--noop</dt> 
<dd>Dump the cudf universe and solution and exit. This is useful to generate a cudf universe from a edsp file</dd> 
<dt>--conf</dt> 
<dd>Use a configuration file. Default in /etc/apt-cudf.conf</dd> 
<dt>-s &lt;solver&gt;</dt> 
 
<dt>--solver &lt;solver&gt;</dt> 
<dd>Specify the external solver to use.</dd> 
<dt>-c &lt;criteria&gt;</dt> 
 
<dt>--criteria &lt;criteria&gt;</dt> 
<dd>Specify the optimization criteria in extended MISC 2012 syntax. This value will be converted into the optimization criteria language understood by the respective solver. <p>As an extension to the MISC 2012 syntax, a variation of the <b>count()</b> measurement is supported by apt-cudf. The extension allows one to minimize or maximize the number of packages in a set that have an EDSP field matching a regular expression. Two formats exist. The first searches for a plain string within the EDSP field value:</p>  <pre>        count(selector,field:=/plain/)
    </pre> <p>While the second one understands the regular expression syntax of the OCaml Re_pcre module:</p>  <pre>        count(selector,field:~/regex/)
    </pre> <p>The regex or plain string are delimitered by any character (the slash was chosen in both above examples) but that character must not be part of the regex or plain string itself (there is no escaping mechanism).</p> <p>This option cannot be used together with the <b>--criteria-plain</b> option.</p> </dd> 
<dt>--criteria-plain &lt;criteria&gt;</dt> 
<dd>This optimization criteria is passed directly to the solver without any prior parsing. <p>This option cannot be used together with the <b>--criteria</b> option.</p> </dd> 
<dt>-e</dt> 
 
<dt>--explain</dt> 
<dd>Print a human-readable summary of the solution.</dd> 
<dt>--native-arch</dt> 
<dd>Specify the native architecture to be used in the edsp -&gt; cudf translation. By default apt-cudf uses apt-config to deduce the native architecture. This option is useful if the edsp was generated on a machine with a different architecture.</dd> 
<dt>--foreign-archs</dt> 
<dd>A comma-separated list of foreign architectures to be used in the edsp -&gt; cudf translation</dd>
</dl> <h2>EXAMPLES</h2>
<p>Find a solution for installing the package ghc which minimizes the packages from experimental:</p>

<pre>        APT_EDSP_DUMP_FILENAME=/tmp/dump.edsp apt-get --simulate install --solver dump -o APT::Solver::Strict-Pinning=false ghc
        apt-cudf -v --solver=aspcud -c &quot;-count(solution,APT-Release:=/a=experimental/),-removed,-changed,-new&quot; /tmp/dump.edsp
</pre>
<p>Usually apt-cudf is not called directly by the user but indirectly by apt-get. So the above would become:</p>

<pre>        apt-get --simulate install --solver aspcud -o APT::Solver::Strict-Pinning=false -o APT::Solver::aspcud::Preferences=&quot;-count(solution,APT-Release:=/a=experimental/),-removed,-changed,-new&quot; ghc/experimental
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>update-cudf-solvers</b>(8), README.cudf-solvers &lt;file:///usr/share/doc/apt-cudf/README.cudf-solvers&gt;, README.Debian &lt;file:///usr/share/doc/apt-cudf/README.Debian&gt;</p> <h2>AUTHOR</h2>
<p>Copyright: (C) 2011 Pietro Abate &lt;pietro.abate@pps.jussieu.fr&gt; Copyright: (C) 2011 Stefano Zacchiroli &lt;zack@debian.org&gt;</p>
<p>License: GNU Lesser General Public License (GPL), version 3 or above</p>
