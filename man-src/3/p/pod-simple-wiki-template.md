---
title: "Pod::Simple::Wiki::Template(3)"
name: "pod-simple-wiki-template"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-wiki-template/"
description: "Pod::Simple::Wiki::Template – A class for creating Pod to Template wiki filters."
---

<p>Pod::Simple::Wiki::Template – A class for creating Pod to Template wiki filters.</p> <h2>SYNOPSIS</h2>
<p>This module isn't used directly. Instead it is called via "Pod::Simple::Wiki":</p><pre><code>    #!/usr/bin/perl -w
    use strict;
    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('template');
    ...</code></pre><p>Convert Pod to a Template wiki format using the installed "pod2wiki" utility:</p><pre><code>    pod2wiki --style template file.pod &gt; file.wiki</code></pre><h2>DESCRIPTION</h2>
<p>This module is used as a boiler plate or example of how to create a new &quot;Pod::Simple::Wiki::&quot; module. See the Portme section below.</p>
<p>The &quot;Pod::Simple::Wiki::Template&quot; module is used for converting Pod text to Wiki text.</p>
<p>Pod (Plain Old Documentation) is a simple markup language used for writing Perl documentation.</p>
<p>For an introduction to Template see: &lt;http://www.portme.org&gt;.</p>
<p>This module isn't generally invoked directly. Instead it is called via &quot;Pod::Simple::Wiki&quot;. See the Pod::Simple::Wiki and pod2wiki documentation for more information.</p> <h2>PORTME</h2>
<p>This module is used as a boiler plate or example of how to create a new &quot;Pod::Simple::Wiki::&quot; module.</p>
<p>If you are thinking of creating a new &quot;Pod::Simple::Wiki::&quot; you should use this module as a basis.</p>
<p><b>Portme</b>. Any comments in the code or documentation that begin with or contain the word &quot;portme&quot; are intended for the &quot;porter&quot;, the person who is creating the new module. You should read all of the &quot;portme&quot; comments and eventually delete them when the module is finished.</p>
<p>The following are some suggested steps in porting the module. For the sake of example say we wish to convert Pod to a format called &quot;portmewiki&quot;. Also for the sake of this example we will assume that you know how to install and work on a module or work on it in a local source tree using &quot;-I./lib&quot; or &quot;-Mblib&quot;.</p> <h3>Portme Step 1</h3>
<p>Fork, clone or download the latest version of &quot;Pod::Simple::Wiki&quot; from the github repository: &lt;http://github.com/jmcnamara/pod-simple-wiki/&gt;</p>
<p>Copy the &quot;/lib/Pod/Simple/Wiki/Template.pm&quot; to a new module &quot;/lib/Pod/Simple/Wiki/Portmewiki.pm&quot;.</p>
<p>The module name should have the first letter capitalised and all others lowercase, i.e, the same as returned by &quot;ucfirst()&quot;.</p> <h3>Portme Step 2</h3>
<p>Edit the module and replace all instances of &quot;Template&quot; with &quot;Portmewiki&quot; (case sensitive).</p>
<p>Then replace all instances of &quot;template&quot; with &quot;portmewiki&quot; (case sensitive).</p> <h3>Portme Step 3</h3>
<p>The module should now work and can now be called as follows:</p>

<pre>    use Pod::Simple::Wiki;
    my $parser = Pod::Simple::Wiki-&gt;new('portmewiki');
</pre>
<p>The default output format, in this configuration is Kwiki.</p> <h3>Portme Step 4</h3>
<p>Write some tests.</p>
<p>Copy the tests in the &quot;/t&quot; directory for one of formats that is similar to the format that you are porting.</p> <h3>Portme Step 5</h3>
<p>Modify the source of &quot;Portmewiki.pm&quot; until all the tests pass and you are happy with the output format.</p>
<p>Start by modifying the &quot;tags&quot; and then move on to the other methods.</p>
<p>If you encounter problems then you can turn on internal debugging:</p>

<pre>    my $parser = Pod::Simple::Wiki-&gt;new('portmewiki');
    $parser-&gt;_debug(1);
    Or for more debug information that you can deal with:
    # At the start of your program and before anything else:
    use Pod::Simple::Debug (5);
    ...
    $parser-&gt;_debug(0);
</pre>
<p>If you find yourself with a difficult porting issue then you may also wish to read Pod::Simple::Methody and Pod::Simple::Subclassing.</p>
<p>Try to maintain the code style of this module. See the source for more information.</p> <h3>Portme Step 6</h3>
<p>Remove or replace all &quot;portme&quot; comments.</p> <h3>Portme Step 7</h3>
<p>Send me a git pull request on Github with libs and tests and I'll release it to CPAN.</p> <h2>METHODS</h2>
<p>Pod::Simple::Wiki::Template inherits all of the methods of &quot;Pod::Simple&quot; and &quot;Pod::Simple::Wiki&quot;. See Pod::Simple and Pod::Simple::Wiki for more details.</p> <h2>Template Specific information</h2>
<p>Portme: Add some information specific to the Template format or this module here. If required.</p> <h2>SEE ALSO</h2>
<p>This module also installs a &quot;pod2wiki&quot; command line utility. See &quot;pod2wiki --help&quot; for details.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Portme McPortme and Portme O'Portme for patches, documentation or bugfixes.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>Please refer to the DISCLAIMER OF WARRANTY in Pod::Simple::Wiki.</p> <h2>AUTHORS</h2>
<p>John McNamara jmcnamara@cpan.org</p>
<p>Portme McPortme portme@portme.org</p> <h2>COPYRIGHT</h2>
<p>MMIII-MMXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
