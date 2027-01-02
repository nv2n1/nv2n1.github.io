---
title: "MetaCPAN::Client::File(3)"
name: "metacpan-client-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-file/"
description: "MetaCPAN::Client::File – A File data object"
---

<p>MetaCPAN::Client::File – A File data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>DESCRIPTION</h2>
<p>A MetaCPAN file entity object.</p> <h2>ATTRIBUTES</h2> <h3>status</h3>
<p>Returns a release status like &quot;backpan&quot;, &quot;cpan&quot;, or &quot;latest&quot;.</p> <h3>date</h3>
<p>An ISO8601 datetime string like &quot;2016-11-19T12:41:46&quot; indicating when the file was uploaded.</p> <h3>author</h3>
<p>The author's PAUSE id.</p> <h3>maturity</h3>
<p>This will be either &quot;release&quot; or &quot;developer&quot;.</p> <h3>directory</h3>
<p>A boolean indicating whether or not the path represents a directory.</p> <h3>indexed</h3>
<p>A boolean indicating whether or not the content is indexed.</p> <h3>documentation</h3>
<p>The name of the module for which this file contains docs. This may be &quot;undef&quot;</p> <h3>id</h3>
<p>The file's internal MetaCPAN id.</p> <h3>authorized</h3>
<p>A boolean indicating whether or not this file was part of an authorized upload.</p> <h3>version</h3>
<p>The distribution version that contains this file.</p> <h3>version_numified</h3>
<p>The numified version of the distribution that contains the file.</p> <h3>release</h3>
<p>The release that contains this file, which will be something like &quot;Moose-2.2004&quot;.</p> <h3>binary</h3>
<p>A boolean indicating whether or not this file contains binary content.</p> <h3>name</h3>
<p>The File's name, without any directory path included.</p> <h3>path</h3>
<p>The file's path <i>within the distribution archive</i>, relative to the root of the archive.</p> <h3>abstract</h3>
<p>If the file contains POD with a &quot;NAME&quot; section, then this attribute will include the abstract portion of the name.</p> <h3>deprecated</h3>
<p>The deprecated field value for this file.</p> <h3>description</h3>
<p>If the file contains POD with a &quot;DESCRIPTION&quot; section, then this attribute will contain that description.</p> <h3>distribution</h3>
<p>The name of the distribution that contains the file.</p> <h3>level</h3>
<p>A 0-indexed indication of how many directories deep this file is, relative to the archive root.</p> <h3>sloc</h3>
<p>If the file contains code, this will contain the number of lines of code in the file.</p> <h3>slop</h3>
<p>If the file contains POD, this will contain the number of lines of POD in the file.</p> <h3>mime</h3>
<p>The file's mime type.</p> <h3>module</h3>
<p>If the file contains module indexed by PAUSE, then this attribute contains an arrayref of hashrefs, one for each module. The hashrefs have the following keys:</p>
<ul> <li>name <p>The module name.</p> </li> <li>indexed <p>Whether or not the file is indexed by MetaCPAN.</p> </li> <li>authorized <p>Whether or not the module is part of an authorized upload.</p> </li> <li>version <p>The version of the module that this file contains.</p> </li> <li>version_numified <p>The numified version of the module that this file contains.</p> </li> <li>associated_pod <p>A path you can use with the &quot;MetaCPAN::Client-&gt;file&quot; method to get the file that contains POD for this module. In most cases, that will be the same file as that one that contains this &quot;module&quot; data.</p> </li>
</ul> <h3>pod_lines</h3>
<p>An arrayref.</p> <h3>stat</h3>
<p>A hashref containing stat() all information about the file. The keys are:</p>
<ul> <li>mtime <p>The Unix epoch of the file's last modified time.</p> </li> <li>mode <p>The file's mode (as an integer, not an octal representation).</p> </li> <li>size <p>The file's size in bytes.</p> </li>
</ul> <h3>download_url</h3>
<p>A URL for the distribution archive that contains this file.</p> <h2>METHODS</h2> <h3>pod</h3>
<pre>    my $pod = $module-&gt;pod(); # default = plain
    my $pod = $module-&gt;pod($type);
</pre>
<p>Returns the POD content for the module/file.</p>
<p>Takes a type as argument.</p>
<p>Supported types: <b>plain</b>, <b>html</b>, <b>x-pod</b>, <b>x-markdown</b>.</p> <h3>source</h3>
<pre>    my $source = $module-&gt;source();
</pre>
<p>Returns the source code for the file.</p> <h3>metacpan_url</h3>
<p>Returns a link to the file source page on MetaCPAN.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
