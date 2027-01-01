---

title: "tpage(1)"
name: "tpage"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpage/"
description: "Template::Tools::tpage – Process templates from command line"
---

<p>Template::Tools::tpage – Process templates from command line</p> <h2>USAGE</h2>
<pre>    tpage [ --define var=value ] file(s)
</pre> <h2>DESCRIPTION</h2>
<p>The <b>tpage</b> script is a simple wrapper around the Template Toolkit processor. Files specified by name on the command line are processed in turn by the template processor and the resulting output is sent to STDOUT and can be redirected accordingly. e.g.</p>

<pre>    tpage myfile &gt; myfile.out
    tpage header myfile footer &gt; myfile.html
</pre>
<p>If no file names are specified on the command line then <b>tpage</b> will read STDIN for input.</p>
<p>The &quot;--define&quot; option can be used to set the values of template variables. e.g.</p>

<pre>    tpage --define author=&quot;Andy Wardley&quot; skeleton.pm &gt; MyModule.pm
</pre> <h3>The <i>.tpagerc</i> Configuration File</h3>
<p>You can use a <i>.tpagerc</i> file in your home directory.</p>
<p>The purpose of this file is to set any <i>global</i> configuration options that you want applied <i>every</i> time <i>tpage</i> is run. For example, you can use the &quot;include_path&quot; to use template files from a generic template directory.</p>
<p>Run &quot;tpage -h&quot; for a summary of the options available.</p>
<p>See Template for general information about the Perl Template Toolkit and the template language and features.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt;</p>
<p>&lt;http://wardley.org/&gt;</p> <h2>VERSION</h2>
<p>2.68, distributed as part of the Template Toolkit version 2.19, released on 27 April 2007.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 1996-2007 Andy Wardley.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>ttree</p>
