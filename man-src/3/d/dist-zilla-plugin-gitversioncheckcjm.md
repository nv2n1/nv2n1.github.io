---
title: "Dist::Zilla::Plugin::GitVersionCheckCJM(3)"
name: "dist-zilla-plugin-gitversioncheckcjm"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-gitversioncheckcjm/"
description: "Dist::Zilla::Plugin::GitVersionCheckCJM – Ensure version numbers are up-to-date"
---

<p>Dist::Zilla::Plugin::GitVersionCheckCJM – Ensure version numbers are up-to-date</p> <h2>VERSION</h2>
<p>This document describes version 4.27 of Dist::Zilla::Plugin::GitVersionCheckCJM, released December 17, 2017 as part of Dist-Zilla-Plugins-CJM version 6.000.</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [GitVersionCheckCJM]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin makes sure that module version numbers are updated as necessary. In a distribution with multiple module, I like to update a module's version only when a change is made to that module. In other words, a module's version is the version of the last distribution release in which it was modified.</p>
<p>This plugin checks each module in the distribution, and makes sure that it matches one of two conditions:</p>
<dl> 
<dt>1.</dt> 
<dd>There is a tag matching the version, and the last commit on that module is included in that tag.</dd> 
<dt>2.</dt> 
<dd>The version matches the distribution's version, and that version has not been tagged yet (i.e., the distribution has not been released).</dd>
</dl>
<p>If neither condition holds, it prints an error message. After checking all modules, it aborts the build if any module had an error.</p> <h2>ATTRIBUTES</h2> <h3>finder</h3>
<p>This FileFinder provides the list of modules that will be checked. The default is &quot;:InstallModules&quot;. The &quot;finder&quot; attribute may be listed any number of times.</p> <h3>single_version</h3>
<p>If set to a true value, all modules in the distribution must have the distribution's version. The default is false, which allows unchanged modules to retain the version of the distribution in which they were last changed.</p> <h2>DEPENDENCIES</h2>
<p>GitVersionCheckCJM requires Dist::Zilla (6 or later). It also requires Git::Wrapper, although it is only listed as a recommended dependency for the distribution (to allow people who don't use Git to use the other plugins.)</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Dist-Zilla-Plugins-CJM AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Dist-Zilla-Plugins-CJM&gt;.</p>
<p>You can follow or contribute to Dist-Zilla-Plugins-CJM's development at &lt;https://github.com/madsen/dist-zilla-plugins-cjm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
