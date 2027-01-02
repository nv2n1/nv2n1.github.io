---
title: "Module::Install::ReadmeFromPod(3)"
name: "module-install-readmefrompod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-readmefrompod/"
description: "Module::Install::ReadmeFromPod – A Module::Install extension to automatically convert POD to a README"
---

<p>Module::Install::ReadmeFromPod – A Module::Install extension to automatically convert POD to a README</p> <h2>SYNOPSIS</h2>
<pre><code>  # In Makefile.PL
  use inc::Module::Install;
  author 'Vestan Pants';
  license 'perl';
  readme_from 'lib/Some/Module.pm';
  readme_from 'lib/Some/Module.pm', { clean =&gt; 1, format =&gt; 'htm', output_file =&gt; 'SomeModule.html' };</code></pre><p>A "README" file will be generated from the POD of the indicated module file.</p><p>Note that the author will need to make sure "Module::Install::ReadmeFromPod" is installed before running the "Makefile.PL". (The extension will be bundled into the user-side distribution).</p><h2>DESCRIPTION</h2>
<p>Module::Install::ReadmeFromPod is a Module::Install extension that generates a &quot;README&quot; file automatically from an indicated file containing POD, whenever the author runs &quot;Makefile.PL&quot;. Several output formats are supported: plain-text, HTML, PDF or manpage.</p> <h2>COMMANDS</h2>
<p>This plugin adds the following Module::Install command:</p>
<dl> 
<dt>&quot;readme_from&quot;</dt> 
<dd>Does nothing on the user-side. On the author-side it will generate a &quot;README&quot; file.  <pre>  readme_from 'lib/Some/Module.pm';
    </pre> <p>If a second parameter is set to a true value then the &quot;README&quot; will be removed at &quot;make distclean&quot;.</p>  <pre>  readme_from 'lib/Some/Module.pm', 1;
    </pre> <p>A third parameter can be used to determine the format of the &quot;README&quot; file.</p>  <pre>  readme_from 'lib/Some/Module.pm', 1, 'htm';
    </pre> <p>Valid formats for this third parameter are:</p> </dd>
</dl> <dl> 
<dt>txt, text</dt> 
<dd>Produce a plain-text &quot;README&quot; file using Pod::Text. The 'txt' format is the default.</dd> 
<dt>htm, html</dt> 
<dd>Produce an HTML &quot;README.htm&quot; file using Pod::Html.</dd> 
<dt>man</dt> 
<dd>Produce a &quot;README.1&quot; manpage using Pod::Man.</dd> 
<dt>md</dt> 
<dd>Produce a &quot;README.md&quot; file using Pod::Markdown.</dd> 
<dt>pdf</dt> 
<dd>Produce a PDF &quot;README.pdf&quot; file with App::pod2pdf if this module is installed.</dd>
</dl> <p>A fourth parameter can be used to supply an output filename.</p>

<pre>  readme_from 'lib/Some/Module.pm', 0, 'pdf', 'SomeModule.pdf';
</pre>
<p>Finally, you can pass additional arguments to the POD formatter that handles the requested format.</p>

<pre>  my @options = ( 'release' =&gt; 1.03, 'section' =&gt; 8 ); # options for Pod::Man
  readme_from 'lib/Some/Module.pm', 1, 'man', undef, @options;
</pre>
<p>But instead of passing this long list of optional arguments to readme_from, you should probably pass these arguments as a named hashref for clarity.</p>

<pre>  my @options = ( 'release' =&gt; 1.03, 'section' =&gt; 8 );
  readme_from 'lib/Some/Module.pm', {clean =&gt; 1, format =&gt; 'man', output_file =&gt; undef, options =&gt; @options};
</pre>
<p>If you use the &quot;all_from&quot; command, &quot;readme_from&quot; will default to that value.</p>

<pre>  all_from 'lib/Some/Module.pm';
  readme_from;              # Create README from lib/Some/Module.pm
  readme_from '','clean';   # Put a empty string before 'clean'
</pre> <h2>AUTHOR</h2>
<p>Chris &quot;BinGOs&quot; Williams</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>Module::Install</p>
<p>Pod::Text</p>
<p>Pod::Html</p>
<p>Pod::Man</p>
<p>Pod::Markdown</p>
<p>App::pod2pdf</p>
