---
title: "modules-used(1)"
name: "modules-used"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modules-used/"
description: "modules-used – List modules used by a set of Perl source files without running them."
---

<p>modules-used – List modules used by a set of Perl source files without running them.</p> <h2>VERSION</h2>
<p>This document describes modules-used version 1.3.0.</p> <h2>USAGE</h2>
<pre>    modules-used source-file [...]
</pre> <h2>DESCRIPTION</h2>
<p>Dumps a list of modules used by some Perl code. Modules are found statically based upon &quot;use&quot; and &quot;require&quot; statements. If use of the base or parent is found, both that module and the referenced ones will be emitted.</p>
<p>Dynamically loaded modules will not be found.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt>X source-file [...]</dt> 
<dd>A list of files to search.</dd>
</dl> <h2>OPTIONS</h2>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Could not find module &quot;%s&quot; in @INC.</dt> 
<dd>Cannot find the location of the named module. Note that this program will not find any dynamically loaded modules.</dd> 
<dt>&quot;%s&quot; does not exist.</dt> 
<dd>Cannot find the file.</dd> 
<dt>&quot;%s&quot; is not readable.</dt> 
<dd>Cannot read the file.</dd> 
<dt>&quot;%s&quot; is a directory.</dt> 
<dd>The &quot;file&quot; was actually a directory.</dd> 
<dt>Could not parse &quot;%s&quot;.</dt> 
<dd>PPI could not interpret the file as a Perl document.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<p>Module::Used</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-module-used@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Devel::Loaded Module::Extract::Namespaces Module::ScanDeps Module::PrintUsed</p> <h2>AUTHOR</h2>
<p>Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright X2008-2012, Elliot Shank &quot;&lt;perl@galumph.com&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
