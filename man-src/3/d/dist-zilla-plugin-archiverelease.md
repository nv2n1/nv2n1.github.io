---
title: "Dist::Zilla::Plugin::ArchiveRelease(3)"
name: "dist-zilla-plugin-archiverelease"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-archiverelease/"
description: "Dist::Zilla::Plugin::ArchiveRelease – Move the release tarball to an archive directory"
---

<p>Dist::Zilla::Plugin::ArchiveRelease – Move the release tarball to an archive directory</p> <h2>VERSION</h2>
<p>This document describes version 6.000 of Dist::Zilla::Plugin::ArchiveRelease, released December 17, 2017 as part of Dist-Zilla-Plugins-CJM version 6.000.</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [ArchiveRelease]
  directory = releases      ; this is the default</code></pre><h2>DESCRIPTION</h2>
<p>If included, this plugin will cause the <i>release</i> command to mark the tarball read-only and move it to an archive directory. You can combine this with another Releaser plugin (like UploadToCPAN), but it must be the last Releaser in your config (or the other Releasers won't be able to find the file being released).</p>
<p>It also acts as a FilePruner in order to prevent Dist::Zilla from including the archived releases in future builds.</p> <h2>ATTRIBUTES</h2> <h3>directory</h3>
<p>The directory to which the tarball will be moved. It may begin with &quot;~&quot; (or &quot;~user&quot;) to mean your (or some other user's) home directory. Defaults to <i>releases</i>. If the directory doesn't exist, it will be created during the BeforeRelease phase.</p>
<p>All files inside this directory will be pruned from the distribution.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Dist-Zilla-Plugins-CJM AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Dist-Zilla-Plugins-CJM&gt;.</p>
<p>You can follow or contribute to Dist-Zilla-Plugins-CJM's development at &lt;https://github.com/madsen/dist-zilla-plugins-cjm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
