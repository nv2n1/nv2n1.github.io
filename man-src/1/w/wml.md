---
title: "wml(1)"
name: "wml"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml/"
description: "WML – Website META Language"
---

<p>WML – Website META Language</p> <h2>VERSION</h2>
<p>2.32.0</p> <h2>SYNOPSIS</h2>
<p>wml [-I PATH] [-i PATH] [-D NAME=STR] [-D NAME~PATH] [-n] [-r] [-O level] [-o [SLICETERM":"]PATH[@CHMODOPT]] [-P PATH] [-E PATH] [-t] [-p STR] [-W STR] [-s] [-v [NUM]] [-q] [inputfile]</p><p>wml [-V [NUM]] [-h]</p><h2>DESCRIPTION</h2>
<p>This is the control program of the <i>Website META Language</i> (WML), a free HTML generation toolkit for Unix, internally consisting of 9 independent languages.</p>
<p>The main idea of WML is a sequential filtering scheme where each language provides one of 9 processing passes. So <i>wml</i> reads <i>inputfile</i> (or from <i>stdin</i> if <i>inputfile</i> is a dash or completely missing), applies passes 1-9 (or only the passes specified by <b>-p</b>) and finally produces one or more <i>outputfile</i>s.</p>
<p>For more details on this processing scheme read the <i>WML Introduction</i> under <b>wml_intro</b>(7) and the <i>WML Tutorial</i> under <b>wml_tutorial</b>(7).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I</b>, <b>--include=</b><i>PATH</i></dt> 
<dd>Adds a <i>directory</i> to the list of user include paths. Use this option to set the runtime environment for pass 1. See <b>wml_p1_ipp</b>(1) for more details.</dd> 
<dt><b>-i</b>, <b>--includefile=</b><i>PATH</i></dt> 
<dd>Pre-loads a particular include <i>file</i>, i.e. virtually adds a  <pre>  #include &quot;PATH&quot;
    </pre> <p>at the top of <i>inputfile</i>. Use this to automatically include default user include files. If you want to include a systems include file you have to surround the <i>PATH</i> with angle brackets, for instance use ``&quot;-i&quot; &quot;&lt;foo/bar.wml&gt;&quot;'' to include the file <i>foo/bar.wml</i> from the system include area. Alternatively you can use the special syntax ``&quot;wml::foo::bar&quot;'' as with the &quot;#use&quot; directive.</p> </dd> 
<dt><b>-D</b>, <b>--define=</b><i>NAME</i><b>=</b><i>STR</i></dt> 
<dd>Defines a variable which can be interpolated in pass 1 (IPP) via &quot;$(NAME)&quot;, in pass 2 (mp4h) via &lt;&quot;get-var NAME&quot;&gt;, in pass 3 (ePerl) via &quot;&lt;:=$NAME:&gt;&quot; and in pass 4 (GNU m4) via &quot;m4_NAME&quot;. A special variant <b>--define=</b><i>NAME</i><b>=UNDEF</b> does the opposite, it deletes previous definitions (which may be different than undefining these variables, e.g. with system defined variables).</dd> 
<dt><b>-D</b>, <b>--define=</b><i>NAME</i><b>~</b><i>PATH</i></dt> 
<dd>Similar to the above but defines a variable holding a pathname which is autoadjusted (see below). It can be interpolated in the same ways as the &quot;NAME=STR&quot; variant from above.</dd> 
<dt><b>-n</b>, <b>--noshebang</b></dt> 
<dd>This forces WML to ignore a possibly contained shebang line in <i>inputfile</i>. This is usually used by WMk, because WMk already parsed this line and supplied the options to WML.</dd> 
<dt><b>-r</b>, <b>--norcfile</b></dt> 
<dd>This forces WML to ignore all <i>.wmlrc</i> files.</dd> 
<dt><b>-c</b>, <b>--nocd</b></dt> 
<dd>When WML processes an input file from another directory, it jumps into that directory before parsing <i>.wmlrc</i> files, and jump back to current directory after. If this option is set, no directory change is made and <i>.wmlrc</i> files are read reative to current working directory.</dd> 
<dt><b>-O</b>, <b>--optimize=</b><i>NUM</i></dt> 
<dd>This is the optimization option which is passed directly to pass 8 (<i>htmlfix</i>). It controls the amount of optimization/stripping which is applied to the generated HTML markup code.</dd> 
<dt><b>-o</b>, <b>--outputfile=</b><i>SLICETERM</i><b>:</b><i>outputfile</i>[<b>@</b><i>CHMODOPT</i>]</dt> 
<dd>This redirects the output to a file. Usually the whole file will be send to <i>stdout</i> (same as &quot;ALL:-&quot;). You can use this option more than once to output to more than one file while using the <i>SLICETERM</i> as a set theory term of slices to determine which contents will be included into each particular output file. The optional <i>CHMODOPT</i> is intended for specifying options for a finally applied <i>chmod</i> command. For instance use ``&quot;u+x&quot;'' to create a file with the execution bit set (Apache's XBitHack feature). See <b>slice</b>(1) for more details.</dd> 
<dt><b>-P</b>, <b>--prolog=</b><i>PATH</i></dt> 
<dd>Runs an prolog filter over the input file. This program receives the data to act on as STDIN and has to produce the filtered data on STDOUT.</dd> 
<dt><b>-E</b>, <b>--epilog=</b><i>PATH</i></dt> 
<dd>Runs an epilogue program over the finally resulting output files. Currently the following WML-specific programs are known: <i>htmlinfo</i>, <i>linklint</i>, <i>tidy</i> and <i>weblint</i>. But you can specify any program which is available in your &quot;PATH&quot;. This program receives the file to act on as its first command line argument. Notice that output is not redirected to this file, so you have to use a wrapper or program specific flags if you want to modify output files.</dd> 
<dt><b>-t</b>, <b>--settime</b></dt> 
<dd>This sets the modification time of all output files to the modification time of <i>intputfile</i> plus 1 second. This is useful because Webservers will generate &quot;Last-Modified&quot; headers and there the editing time is more important than the generation time. The 1 second offset is for the dependencies of Makefiles.</dd> 
<dt><b>-M</b>, <b>--depend</b>[<b>=</b><i>OPTIONS</i>]</dt> 
<dd>Output a rule suitable for `make' describing the dependencies of each output file, as `gcc' does. It has only sense when the <b>-o</b> option is used. No processing is done except for the first pass. <p>The <b>D</b> flag option writes the rule to a dependency file. The name of this file is obtained by replacing the suffix of the output file by &quot;.d&quot;.</p> <p>The <b>M</b> flag option deletes the system files from the list of dependencies.</p> </dd> 
<dt><b>-p</b>, <b>--pass=</b><i>STR</i></dt> 
<dd>Specifies which of the passes described above are actually applied under runtime. The argument <i>STR</i> is a comma-separated list of pass numbers with one special case: You can write &quot;X-Y&quot; for all passes &quot;X...Y&quot;. When pass 9 is not part of <i>STR</i> the resulting output is written to <i>STDOUT</i>. Default is the string ``&quot;1-9&quot;''.</dd> 
<dt><b>-W</b>, <b>--passoption=</b><i>NUM</i>,<i>STR</i></dt> 
<dd>Set option <i>STR</i> for the pass <i>NUM</i>.</dd> 
<dt><b>-s</b>, <b>--safe</b></dt> 
<dd>This disables some Perl hacks inside WML which speedup processing by reducing the forking overhead when running the various passes. <p>Without this option WML pre-compiles the passes 1,5,6,7,8 (which are written in Perl!) into a different namespace of the currently running Perl interpreter instead of running them externally via system(). The effect is that these programs are run from within the same Perl interpreter thus saving five CPU- and time-intensive fork()'s. The actual gain is between 2 and 4 seconds of processing time. Although experience showed that it works great, the theoretical problem still is, that this approach is somewhat risky due to internal Perl variable conflicts.</p> <p>Use this option to disable these speedups by forcing WML to use the safe fork() approach.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b>[<b>=</b><i>NUM</i>]</dt> 
<dd>This sets verbose mode (from 1 to 9) where some processing information will be given on the console. Useful for debugging. This option also gets passed to some of the filtering programs. Default is no verbosity and just <b>-v</b> means <b>-v1</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>This sets quiet mode where the processing prop is no longer displayed. Use this option when running <i>wml</i> as a batch job. This option is automatically forced when <i>inputfile</i> is missing. Then WML automatically reads from <i>stdin</i> in quiet mode.</dd> 
<dt><b>-V</b>, <b>--version</b>[<b>=</b><i>NUM</i>]</dt> 
<dd>Gives the version identification string and disclaimer (no <i>NUM</i> or <i>NUM</i> &gt;= 1), the WML build information (<i>NUM</i> &gt;= 2) and the Perl build information (<i>NUM</i> &gt;= 3). Use this option to get a brief description of your installed WML system, especially when reporting bugs to the author.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the usage summary page.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>DEFINED VARIABLES</h3>
<p>The following variables are always defined by <i>wml</i> under runtime and are usually interpolated via &lt;&quot;get-var NAME&quot;&gt; inside Pass 2 and via $NAME in Pass 3.</p>
<dl> 
<dt>WML_SRC_DIRNAME</dt> 
<dd>The current working directory from where <i>wml</i> was started. An absolute Unix filesystem path.</dd> 
<dt>WML_SRC_FILENAME</dt> 
<dd>The name of the <i>inputfile</i> from the command line. Useful when running <i>wml</i> on a bulk of files and includefiles have to determine in which they are included.</dd> 
<dt>WML_SRC_BASENAME</dt> 
<dd>The basename of the <i>inputfile</i>, i.e. the &quot;WML_SRC_FILENAME&quot;, but with the extension already stripped.</dd> 
<dt>WML_SRC_TIME</dt> 
<dd>The last modification time of <i>inputfile</i> in time() format. Useful inside footers when customized date format is needed.</dd> 
<dt>WML_SRC_CTIME</dt> 
<dd>The last modification time of <i>inputfile</i> in ctime() format. Useful inside footers include files.</dd> 
<dt>WML_SRC_ISOTIME</dt> 
<dd>The last modification time of <i>inputfile</i> in ISO &quot;yyyy-mm-dd hh:mm:ss&quot; format. Useful inside footers include files.</dd> 
<dt>WML_SRC_USERNAME</dt> 
<dd>The Unix username of the user who own <i>inputfile</i>.</dd> 
<dt>WML_SRC_REALNAME</dt> 
<dd>The realname of the user who own <i>inputfile</i>.</dd> 
<dt>WML_GEN_TIME</dt> 
<dd>The current time of generation in time() format. Useful inside footers when customized date format is needed.</dd> 
<dt>WML_GEN_CTIME</dt> 
<dd>The current time of generation in ctime() format. Useful inside footers include files.</dd> 
<dt>WML_GEN_ISOTIME</dt> 
<dd>The current time of generation in ISO &quot;yyyy-mm-dd hh:mm:ss&quot; format. Useful inside footers include files.</dd> 
<dt>WML_GEN_USERNAME</dt> 
<dd>The Unix username of the user who runs the <i>wml</i> process.</dd> 
<dt>WML_GEN_REALNAME</dt> 
<dd>The realname of the user who runs the <i>wml</i> process.</dd> 
<dt>WML_GEN_HOSTNAME</dt> 
<dd>The name of the host on which the <i>wml</i> command runs.</dd> 
<dt>WML_LOC_PREFIX</dt> 
<dd>The location prefix where WML was installed to at built time.</dd> 
<dt>WML_LOC_BINDIR</dt> 
<dd>The directory where WML's binaries were installed to at built time.</dd> 
<dt>WML_LOC_LIBDIR</dt> 
<dd>The directory where WML's library files were installed to at built time.</dd> 
<dt>WML_LOC_MANDIR</dt> 
<dd>The directory where WML's manual pages were installed to at built time.</dd> 
<dt>WML_VERSION</dt> 
<dd>The version identification string of WML. Use this for instance in HTML comments inside header includes to identify the generation tools version.</dd>
</dl> <h3>USED VARIABLES</h3>
<dl> 
<dt>&quot;WMLOPTS&quot;</dt> 
<dd>This variable can contain a string of options. Usually this is used by Bourne-Shell users like  <pre>  $ WMLOPTS=&quot;-DNAME1=VALUE2 -DNAME2=VALUE2&quot;
  $ export WMLOPTS
    </pre> <p>and by C-Shell users like</p>  <pre>  $ setenv WMLOPTS &quot;-DNAME1=VALUE2 -DNAME2=VALUE2&quot;
    </pre> <p>to make sure some variables are defined for all runs of <i>wml</i>.</p> </dd> 
<dt>&quot;PAGER&quot;</dt> 
<dd>This variable contains the pager WML is to use. WML uses a pager when called with the <b>--verbose=</b><i>NUM</i> or <b>-v</b><i>NUM</i> option respectively and <i>NUM</i> is 3 or higher and therefore showing the processed data after each pass. Default is 'more'.</dd> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>This variable contains the directory WML stores its temporary files in. Default is '/tmp'.</dd>
</dl> <h2>USER FILES</h2>
<dl> 
<dt><i>$HOME</i><i>/.wmlrc</i> and <i>(../)*.wmlrc</i></dt> 
<dd>These files can also contain option strings, one option per line. Usually the contents is one or more <b>-D</b> options, especially auto-adjusted ones:  <pre>  -DROOTREL~.
  -DROOTABS=http://thishost/thisarea/
     :
  -DNAME1=VALUE1
  -DNAME2=VALUE2
     :
    </pre> </dd>
</dl> <h2>STANDARD INCLUDE FILES</h2>
<p>WML is shipped with a standard set of include files. You can directly include them via</p>

<pre>  #use wml::category::name
</pre>
<p>and read their own documentation via</p>

<pre>  $ man wml::category::name
</pre>
<p>See <b>wml::all</b>(3) for a description of all available include files.</p> <h2>SPECIAL FEATURES</h2>
<p>The WML control frontend provides a few special features on its own:</p>
<dl> 
<dt>Shebang Line Support</dt> 
<dd>WML recognizes a <i>shebang</i> line (``&quot;#!wml&quot; <i>options</i>'') in the <i>.wml</i> files and automatically adds <i>options</i> to its command line. This line is also used by WMk. Two special features in contrast to shebang lines for the Unix loader are available: WML's shebang line can be continued via a backslash character and the constructs %DIR and %&lt;BASE&gt; are interpolated (where %DIR is the path to the directory the source while resides and %BASE is the filename of the source file without any extension). <p>Example:</p>  <pre>  #!wml -o (ALL-LANG_*)+LANG_EN:%BASE.en.html \
        -o (ALL-LANG_*)+LANG_DE:%BASE.de.html
    </pre> </dd> 
<dt>Data Protection Container Tag</dt> 
<dd>WML provides an own internal container tag named &quot;&lt;protect [pass=SPEC]&gt;&quot;...&quot;&lt;/protect&gt;&quot; which can be used to protect any type of data from being processed by any WML pass. When no &quot;pass&quot; attribute is given <i>SPEC</i> defaults to &quot;1-9&quot;. When you use &quot;pass&quot; then <i>SPEC</i> can be either &quot;#-&quot;, &quot;-#&quot;, &quot;#-#&quot; or a comma separated list of passes, while &quot;#&quot; can be between 1 and 9. <p>Example:</p>  <pre>   &lt;script language=&quot;JavaScript&quot;&gt;
   &lt;protect pass=2&gt;
   ...
   output = &quot;&lt;PRE&gt;&lt;DIV ALIGN=\&quot;CENTER\&quot;&gt;&lt;B&gt;&quot; + help_string + &quot;&lt;/B&gt;&lt;/DIV&gt;&lt;/PRE&gt;&quot;
   ...
   &lt;/protect&gt;
   &lt;/script&gt;
    </pre> <p>Warning:</p> <p>Since WML 2.0.3, pass 1 includes extra stuff to help keeping information about line numbers relevant (a la cpp). So when writing</p>  <pre>   &lt;protect pass=2&gt;
   #include 'foo'
   &lt;/protect&gt;
    </pre> <p>these extra commands will not be interpreted during pass 2 and will remain on output. To suppress them, either compile with &quot;-W1,-N&quot; flag, or write</p>  <pre>   &lt;protect pass=2&gt;
   #include 'foo' IPP_NOSYNCLINES
   &lt;/protect&gt;
    </pre> </dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>SEE ALSO</h2>
<p><b>wmd</b>(1), <b>wml_faq</b>(7), <b>wml_intro</b>(7), <b>wml_tutorial</b>(7), <b>wml_tags</b>(7), <b>wml::all</b>(3).</p>
