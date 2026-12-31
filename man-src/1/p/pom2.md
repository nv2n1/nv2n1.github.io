---

title: "pom2(1)"
name: "pom2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pom2/"
description: "pom2 – convert POD to Text, HTML, etc., with Pod::POM"
---

<p>pom2 – convert POD to Text, HTML, etc., with Pod::POM</p> <h2>SYNOPSIS</h2>
<pre><code>    pom2 text MyFile.pm &gt; MyFile.txt
    pom2 html MyFile.pm &gt; MyFile.html
    pom2 pod  MyFile.pm &gt; Myfile.pod
    pom2 format [options] MyFile.pm &gt; Myfile.xyz</code></pre><h2>DESCRIPTION</h2>
<p>This script uses &quot;Pod::POM&quot; to convert a Pod document into text, HTML, back into Pod (e.g. to normalise a document to fix any markup errors), or any other format for which you have a view module.</p>
<p>If the viewer is not one of the viewers bundled with &quot;Pod::POM&quot;, the script searches for an installed &quot;Pod::POM::View&quot; module that matches the specified format. For example if you have &quot;Pod::POM::View::DocBook&quot; installed then you could say:</p>

<pre>    pod2 docbook MyFile.pm &gt; MyFile.xml
</pre>
<p>If any options other than &quot;--help&quot; are specified then they are passed to the constructor method of the view class. For example:</p>

<pre>    pod2 docbook --root=chapter --titlecasing MyFile.pm &gt; MyFile.xml
</pre>
<p>would convert the Pod document to a DocBook chapter document with the titlecasing option enabled. Note that any string prefixed by &quot;&quot;--&quot;&quot; is taken as a valid option and passed to the constructor; if no value is specified then a value of 1 is passed in.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@kfs.org&gt;</p>
<p>extended by Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt;</p> <h2>VERSION</h2>
<p>This is version 0.3 of pom2.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000, 2001 Andy Wardley. All Rights Reserved.</p>
<p>Copyright (C) 2009 Andrew Ford. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>For further information please see Pod::POM.</p>
