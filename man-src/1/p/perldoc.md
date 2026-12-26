---

title: "perldoc(1)"
name: "perldoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perldoc/"
description: "perldoc – Look up Perl documentation in Pod format."
---

<p>perldoc – Look up Perl documentation in Pod format.</p> <h2>SYNOPSIS</h2>
<pre><code>    perldoc [-h] [-D] [-t] [-u] [-m] [-l] [-U] [-F]
        [-i] [-V] [-T] [-r]
        [-d destination_file]
        [-o formatname]
        [-M FormatterClassName]
        [-w formatteroption:value]
        [-n nroff-replacement]
        [-X]
        [-L language_code]
        PageName|ModuleName|ProgramName|URL</code></pre><p>Examples:</p><pre><code>    perldoc -f BuiltinFunction
    perldoc -L it -f BuiltinFunction
    perldoc -q FAQ Keyword
    perldoc -L fr -q FAQ Keyword
    perldoc -v PerlVariable
    perldoc -a PerlAPI</code></pre><p>See below for more description of the switches.</p><h2>DESCRIPTION</h2>
<p><b>perldoc</b> looks up documentation in .pod format that is embedded in the perl installation tree or in a perl script, and displays it using a variety of formatters. This is primarily used for the documentation for the perl library modules.</p>
<p>Your system may also have man pages installed for those modules, in which case you can probably just use the <b><a href="/docs/linux/man/1-man/">man</a></b>(1) command.</p>
<p>If you are looking for a table of contents to the Perl library modules documentation, see the perltoc page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints out a brief <b>h</b>elp message.</dd> 
<dt><b>-D</b></dt> 
<dd><b>D</b>escribes search for the item in <b>d</b>etail.</dd> 
<dt><b>-t</b></dt> 
<dd>Display docs using plain <b>t</b>ext converter, instead of nroff. This may be faster, but it probably won't look as nice.</dd> 
<dt><b>-u</b></dt> 
<dd>Skip the real Pod formatting, and just show the raw Pod source (<b>U</b>nformatted)</dd> 
<dt><b>-m</b> <i>module</i></dt> 
<dd>Display the entire module: both code and unformatted pod documentation. This may be useful if the docs don't explain a function in the detail you need, and you'd like to inspect the code directly; perldoc will find the file for you and simply hand it off for display.</dd> 
<dt><b>-l</b></dt> 
<dd>Display on<b>l</b>y the file name of the module found.</dd> 
<dt><b>-U</b></dt> 
<dd>When running as the superuser, don't attempt drop privileges for security. This option is implied with <b>-F</b>. <p><b>NOTE</b>: Please see the heading SECURITY below for more information.</p> </dd> 
<dt><b>-F</b></dt> 
<dd>Consider arguments as file names; no search in directories will be performed. Implies <b>-U</b> if run as the superuser.</dd> 
<dt><b>-f</b> <i>perlfunc</i></dt> 
<dd>The <b>-f</b> option followed by the name of a perl built-in function will extract the documentation of this function from perlfunc. <p>Example:</p>  <pre>      perldoc -f sprintf
    </pre> </dd> 
<dt><b>-q</b> <i>perlfaq-search-regexp</i></dt> 
<dd>The <b>-q</b> option takes a regular expression as an argument. It will search the <b>q</b>uestion headings in perlfaq[1-9] and print the entries matching the regular expression. <p>Example:</p>  <pre>     perldoc -q shuffle
    </pre> </dd> 
<dt><b>-a</b> <i>perlapifunc</i></dt> 
<dd>The <b>-a</b> option followed by the name of a perl api function will extract the documentation of this function from perlapi. <p>Example:</p>  <pre>     perldoc -a newHV
    </pre> </dd> 
<dt><b>-v</b> <i>perlvar</i></dt> 
<dd>The <b>-v</b> option followed by the name of a Perl predefined variable will extract the documentation of this variable from perlvar. <p>Examples:</p>  <pre>     perldoc -v '$&quot;'
     perldoc -v @+
     perldoc -v DATA
    </pre> </dd> 
<dt><b>-T</b></dt> 
<dd>This specifies that the output is not to be sent to a pager, but is to be sent directly to STDOUT.</dd> 
<dt><b>-d</b> <i>destination-filename</i></dt> 
<dd>This specifies that the output is to be sent neither to a pager nor to STDOUT, but is to be saved to the specified filename. Example: &quot;perldoc -oLaTeX -dtextwrapdocs.tex Text::Wrap&quot;</dd> 
<dt><b>-o</b> <i>output-formatname</i></dt> 
<dd>This specifies that you want Perldoc to try using a Pod-formatting class for the output format that you specify. For example: &quot;-oman&quot;. This is actually just a wrapper around the &quot;-M&quot; switch; using &quot;-o<i>formatname</i>&quot; just looks for a loadable class by adding that format name (with different capitalizations) to the end of different classname prefixes. <p>For example, &quot;-oLaTeX&quot; currently tries all of the following classes: Pod::Perldoc::ToLaTeX Pod::Perldoc::Tolatex Pod::Perldoc::ToLatex Pod::Perldoc::ToLATEX Pod::Simple::LaTeX Pod::Simple::latex Pod::Simple::Latex Pod::Simple::LATEX Pod::LaTeX Pod::latex Pod::Latex Pod::LATEX.</p> </dd> 
<dt><b>-M</b> <i>module-name</i></dt> 
<dd>This specifies the module that you want to try using for formatting the pod. The class must at least provide a &quot;parse_from_file&quot; method. For example: &quot;perldoc -MPod::Perldoc::ToChecker&quot;. <p>You can specify several classes to try by joining them with commas or semicolons, as in &quot;-MTk::SuperPod;Tk::Pod&quot;.</p> </dd> 
<dt><b>-w</b> <i>option:value</i> or <b>-w</b> <i>option</i></dt> 
<dd>This specifies an option to call the formatter <b>w</b>ith. For example, &quot;-w textsize:15&quot; will call &quot;$formatter-&gt;textsize(15)&quot; on the formatter object before it is used to format the object. For this to be valid, the formatter class must provide such a method, and the value you pass should be valid. (So if &quot;textsize&quot; expects an integer, and you do &quot;-w textsize:big&quot;, expect trouble.) <p>You can use &quot;-w optionname&quot; (without a value) as shorthand for &quot;-w optionname:<i>TRUE</i>&quot;. This is presumably useful in cases of on/off features like: &quot;-w page_numbering&quot;.</p> <p>You can use an &quot;=&quot; instead of the &quot;:&quot;, as in: &quot;-w textsize=15&quot;. This might be more (or less) convenient, depending on what shell you use.</p> </dd> 
<dt><b>-X</b></dt> 
<dd>Use an index if it is present. The <b>-X</b> option looks for an entry whose basename matches the name given on the command line in the file &quot;$Config{archlib}/pod.idx&quot;. The <i>pod.idx</i> file should contain fully qualified filenames, one per line.</dd> 
<dt><b>-L</b> <i>language_code</i></dt> 
<dd>This allows one to specify the <i>language code</i> for the desired language translation. If the &quot;POD2::&lt;language_code&gt;&quot; package isn't installed in your system, the switch is ignored. All available translation packages are to be found under the &quot;POD2::&quot; namespace. See POD2::IT (or POD2::FR) to see how to create new localized &quot;POD2::*&quot; documentation packages and integrate them into Pod::Perldoc.</dd> 
<dt><b>PageName|ModuleName|ProgramName|URL</b></dt> 
<dd>The item you want to look up. Nested modules (such as &quot;File::Basename&quot;) are specified either as &quot;File::Basename&quot; or &quot;File/Basename&quot;. You may also give a descriptive name of a page, such as &quot;perlfunc&quot;. For URLs, HTTP and HTTPS are the only kind currently supported. <p>For simple names like 'foo', when the normal search fails to find a matching page, a search with the &quot;perl&quot; prefix is tried as well. So &quot;perldoc intro&quot; is enough to find/render &quot;perlintro.pod&quot;.</p> </dd> 
<dt><b>-n</b> <i>some-formatter</i></dt> 
<dd>Specify replacement for groff</dd> 
<dt><b>-r</b></dt> 
<dd>Recursive search.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case.</dd> 
<dt><b>-V</b></dt> 
<dd>Displays the version of perldoc you're running.</dd>
</dl> <h2>SECURITY</h2>
<p>Because <b>perldoc</b> does not run properly tainted, and is known to have security issues, when run as the superuser it will attempt to drop privileges by setting the effective and real IDs to nobody's or nouser's account, or -2 if unavailable. If it cannot relinquish its privileges, it will not run.</p>
<p>See the &quot;-U&quot; option if you do not want this behavior but <b>beware</b> that there are significant security risks if you choose to use &quot;-U&quot;.</p>
<p>Since 3.26, using &quot;-F&quot; as the superuser also implies &quot;-U&quot; as opening most files and traversing directories requires privileges that are above the nobody/nogroup level.</p> <h2>ENVIRONMENT</h2>
<p>Any switches in the &quot;PERLDOC&quot; environment variable will be used before the command line arguments.</p>
<p>Useful values for &quot;PERLDOC&quot; include &quot;-oterm&quot;, &quot;-otext&quot;, &quot;-ortf&quot;, &quot;-oxml&quot;, and so on, depending on what modules you have on hand; or the formatter class may be specified exactly with &quot;-MPod::Perldoc::ToTerm&quot; or the like.</p>
<p>&quot;perldoc&quot; also searches directories specified by the &quot;PERL5LIB&quot; (or &quot;PERLLIB&quot; if &quot;PERL5LIB&quot; is not defined) and &quot;PATH&quot; environment variables. (The latter is so that embedded pods for executables, such as &quot;perldoc&quot; itself, are available.)</p>
<p>In directories where either &quot;Makefile.PL&quot; or &quot;Build.PL&quot; exist, &quot;perldoc&quot; will add &quot;.&quot; and &quot;lib&quot; first to its search path, and as long as you're not the superuser will add &quot;blib&quot; too. This is really helpful if you're working inside of a build directory and want to read through the docs even if you have a version of a module previously installed.</p>
<p>&quot;perldoc&quot; will use, in order of preference, the pager defined in &quot;PERLDOC_PAGER&quot;, &quot;MANPAGER&quot;, or &quot;PAGER&quot; before trying to find a pager on its own. (&quot;MANPAGER&quot; is not used if &quot;perldoc&quot; was told to display plain text or unformatted pod.)</p>
<p>When using perldoc in it's &quot;-m&quot; mode (display module source code), &quot;perldoc&quot; will attempt to use the pager set in &quot;PERLDOC_SRC_PAGER&quot;. A useful setting for this command is your favorite editor as in &quot;/usr/bin/nano&quot;. (Don't judge me.)</p>
<p>One useful value for &quot;PERLDOC_PAGER&quot; is &quot;less -+C -E&quot;.</p>
<p>Having PERLDOCDEBUG set to a positive integer will make perldoc emit even more descriptive output than the &quot;-D&quot; switch does; the higher the number, the more it emits.</p> <h2>CHANGES</h2>
<p>Up to 3.14_05, the switch <b>-v</b> was used to produce verbose messages of <b>perldoc</b> operation, which is now enabled by <b>-D</b>.</p> <h2>SEE ALSO</h2>
<p>perlpod, Pod::Perldoc</p> <h2>AUTHOR</h2>
<p>Current maintainer: Mark Allen &quot;&lt;mallen@cpan.org&gt;&quot;</p>
<p>Past contributors are: brian d foy &quot;&lt;bdfoy@cpan.org&gt;&quot; Adriano R. Ferreira &quot;&lt;ferreira@cpan.org&gt;&quot;, Sean M. Burke &quot;&lt;sburke@cpan.org&gt;&quot;, Kenneth Albanowski &quot;&lt;kjahds@kjahds.com&gt;&quot;, Andy Dougherty &quot;&lt;doughera@lafcol.lafayette.edu&gt;&quot;, and many others.</p>
