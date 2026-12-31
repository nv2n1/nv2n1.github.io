---

title: "shtool-platform(1)"
name: "shtool-platform"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-platform/"
description: "shtool-platform – GNU shtool Unix platform identification"
---

<p>shtool-platform – GNU shtool Unix platform identification</p> <h2>SYNOPSIS</h2>
<pre><code>shtool platform [-F|--format format] [-S|--sep string] [-C|--conc string] [-L|--lower] [-U|--upper] [-v|--verbose] [-c|--concise] [-n|--newline] [-d|--debug] [-t|--type type] [-n|--newline] [-d|--debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>shtool platform</b> is a flexible Unix platform identification program. It distinguishes a platform according to its <i>hardware architecture</i> and <i>operating system</i>. For both there is a <i>class</i>, <i>product</i> and <i>technology</i> identification. For each of those six identifications, there is a <i>verbose</i>, <i>regular</i> and <i>concise</i> version.</p>
<p>This leads to eighteen (2x3x3) available identification strings for each platform, from which usually 2 are chosen in a particular situation. This is done by assembling the platform identification string using a <i>format</i> string containing one or more identification constructs of the forms &quot;&quot;%[xx]&quot;&quot; (verbose), &quot;&quot;%{xx}&quot;&quot; (regular) and &quot;&quot;%&lt;xx&gt;&quot;&quot; (concise).</p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-F</b>, <b>--format</b> <i>format</i></dt> 
<dd>This option controls the output formatting of this program. It is a plain-text string with the &quot;&quot;%&quot;<i>xx</i>&quot; constructs which expand to the various platform information strings. &quot;&quot;%{&quot;<i>xx</i>&quot;}&quot;&quot; is the canonical regular version of the information. &quot;&quot;%[&quot;<i>xx</i>&quot;]&quot;&quot; is the verbose version of the information. &quot;&quot;%&lt;&quot;<i>xx</i>&quot;&gt;&quot;&quot; is the concise version of the information. In total, the following constructs are available for expansion:  <pre> %[ac]    verbose hardware architecture class
 %{ac}    regular hardware architecture class
 %&lt;ac&gt;    concise hardware architecture class
 %[ap]    verbose hardware architecture product
 %{ap}    regular hardware architecture product
 %&lt;ap&gt;    concise hardware architecture product
 %[at]    verbose hardware architecture technology
 %{at}    regular hardware architecture technology
 %&lt;at&gt;    concise hardware architecture technology
 %[sc]    verbose operating system class
 %{sc}    regular operating system class
 %&lt;sc&gt;    concise operating system class
 %[sp]    verbose operating system product
 %{sp}    regular operating system product
 %&lt;sp&gt;    concise operating system product
 %[st]    verbose operating system technology
 %{st}    regular operating system technology
 %&lt;st&gt;    concise operating system technology
    </pre> <p>The default <i>format</i> string is &quot;&quot;%{sp} (%{ap})&quot;&quot;, providing the regular operating system and hardware architecture product information.</p> </dd> 
<dt><b>-S</b>, <b>--sep</b> <i>string</i></dt> 
<dd>This option sets the word <i>separation</i> string for the platform information strings. By default it is &quot;&quot; &quot;&quot; (whitespace). It is especially used for separating the operating system name and the operating system version.</dd> 
<dt><b>-C</b>, <b>--conc</b> <i>string</i></dt> 
<dd>This option sets the word <i>concatenation</i> string for the platform information strings. By default it is &quot;&quot;/&quot;&quot;. It is especially used to concatenate multiple parts in operating system name and version parts.</dd> 
<dt><b>-L</b>, <b>--lower</b></dt> 
<dd>This options enforces conversion of the output to all <i>lower</i> case.</dd> 
<dt><b>-U</b>, <b>--upper</b></dt> 
<dd>This options enforces conversion of the output to all <i>upper</i> case.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>This option enforces verbose versions of all expansion constructs in <i>format</i> string of option <b>-F</b>. It is equal to specifying all expansion constructs as &quot;&quot;%[&quot;<i>xx</i>&quot;]&quot;&quot;.</dd> 
<dt><b>-c</b>, <b>--concise</b></dt> 
<dd>This option enforces concise versions of all expansion constructs in <i>format</i> string of option <b>-F</b>. It is equal to specifying all expansion constructs as &quot;&quot;%&lt;&quot;<i>xx</i>&quot;&gt;&quot;&quot;.</dd> 
<dt><b>-n</b>, <b>--no-newline</b></dt> 
<dd>This option omits the usual trailing newline character in the output.</dd> 
<dt><b>-t</b>, <b>--type</b> <i>type</i></dt> 
<dd>This option is a meta option which internally sets options <b>-F</b>, <b>-S</b>, <b>-C</b>, <b>-L</b>, <b>-U</b>, <b>-v</b> or <b>-c</b> according to <i>TYPE</i>. It can be used to easily specify various commonly known outputs. The following <i>TYPE</i>s are available:</dd>
</dl> <dl> 
<dt><b>binary</b></dt> 
<dd>Binary Package Id (OpenPKG RPM). This is equal to &quot;&quot;-F '%&lt;ap&quot;-%&lt;sp&gt;' -L -S '' -C '+'&gt;&quot; and results in outputs like &quot;&quot;ix86-freebsd4.9&quot;&quot; and &quot;&quot;ix86-debian3.0&quot;&quot;.</dd> 
<dt><b>build</b></dt> 
<dd>Build-Time Checking (OpenPKG RPM). This is equal to &quot;&quot;-F '%&lt;at&quot;-%&lt;st&gt;' -L -S '' -C '+'&gt;&quot; and results in outputs like &quot;&quot;i686-freebsd4.9&quot;&quot; and &quot;&quot;i586-linux2.4&quot;&quot;.</dd> 
<dt><b>gnu</b></dt> 
<dd>GNU <i>config.guess</i> Style Id. This is similar to <b>build</b> and is equal to &quot;&quot;-F '&quot;%&lt;at&quot;-unknown-%&lt;st&gt;' -L -S '' -C '+'&gt;&quot; and results in outputs like &quot;&quot;i686-unknown-freebsd4.9&quot;&quot; and &quot;&quot;i586-unknown-linux2.4&quot;&quot;.</dd> 
<dt><b>web</b></dt> 
<dd>HTTP Server Header Id. This is equal to &quot;&quot;-F '&quot;%&lt;sp&quot;-%&lt;ac&gt;' -S '/' -C '+'&gt;&quot; and results in outputs like &quot;&quot;FreeBSD/4.9-iX86&quot;&quot; and &quot;&quot;Debian/3.0-iX86&quot;&quot;.</dd> 
<dt><b>summary</b></dt> 
<dd>Human Readable Verbose Summary Information. This is equal to &quot;-F 'Class: %[sc] (%[ac])\nProduct: %[sp] (%[ap])\nTechnology: %[st] (%[at])' -S ' ' -C '/'&quot; and results in outputs like:  <pre> Class:      4.4BSD (iX86)
 Product:    FreeBSD 4.9-RC (iX86)
 Technology: FreeBSD 4.9-RC (i686)
    </pre> <p>and</p>  <pre> Class:      LSB (iX86)
 Product:    Debian GNU/Linux 3.0 (iX86)
 Technology: GNU/Linux 2.2/2.4 (i686)
    </pre> </dd> 
<dt><b>all-in-one</b></dt> 
<dd>All-In-One Full-Table Information. This just outputs really all 2x2x3 identification strings as a table.</dd>
</dl> 
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>This option enables some internal debugging messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>This option outputs the version information of <b>shtool platform</b> only.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This option outputs the usage information of <b>shtool platform</b> only.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following real-life use cases are known:</p>
<dl> 
<dt><b>OpenPKG</b> build-time decisions</dt> 
<dd> <pre> $ platform -c -L -S &quot;&quot; -C &quot;+&quot; -F &quot;%at-%st&quot;
 $ platform -c -L -S &quot;&quot; -C &quot;+&quot; -F &quot;%ac-%sc&quot;
    </pre> </dd> 
<dt><b>OpenPKG</b> binary RPM packages</dt> 
<dd> <pre> $ platform -c -L -S &quot;&quot; -C &quot;+&quot; -F &quot;%ap-%sp&quot;
    </pre> </dd> 
<dt><i>README</i> files</dt> 
<dd> <pre> $ platform -v -F &quot;%sp (%ap)&quot;
 $ platform -v -F &quot;%sc (%ac)&quot;
    </pre> </dd> 
<dt>Debugging</dt> 
<dd> <pre> $ platform --type=all-in-one
    </pre> </dd>
</dl> <h2>SUPPORT</h2>
<p><b>shtool platform</b> currently knows the following particular Unix platforms in detail: FreeBSD, NetBSD, OpenBSD, Linux, Sun Solaris, SCO UnixWare, QNX Neutrino, SGI IRIX, HP HP-UX, HP Tru64, IBM AIX and Apple Mac OS X Darwin.</p>
<p>All other Unix platforms are recognized through generic <b><a href="/docs/linux/man/1-uname/">uname</a></b>(1) information and so usually can be identified sufficiently, although the identification might be not as precise as possible.</p> <h2>HISTORY</h2>
<p><b>shtool platform</b> was implemented in September 2003 by <i>Ralf S.</i> <i>Engelschall</i> for use in the <b>OSSP</b> and <b>OpenPKG</b> projects. It was prompted by the need in <b>OpenPKG</b> to have both product (for RPM filenames) and technology (for build-time decisions) identifiers for the Unix platforms, OpenPKG packages are maintained for. It was inspired by the <b>GNU</b> <i>config.guess</i> and the old <b>GNU shtool</b> <i>guessos</i> command.</p>
<p>The major difference to <b>GNU</b> <i>config.guess</i> is that <b>shtool platform</b> does not use a <i>vendor</i> identification (cannot be determined most of the time and is not used at all in all projects I've ever seen) and is a lot more flexible (class, product and technology identifications combined with verbose, regular and concise outputs). The drawback of <b>shtool platform</b> is that it (still) knows less particular platforms, although the generic platform identification is sufficient enough most of the time.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uname/">uname</a></b>(3), GNU <i>config.guess</i>.</p>
