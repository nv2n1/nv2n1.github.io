---
title: "perl-reversion(1)"
name: "perl-reversion"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl-reversion/"
description: "perl-reversion – Manipulate project version numbers"
---

<p>perl-reversion – Manipulate project version numbers</p> <h2>SYNOPSIS</h2>
<p>perl-reversion [options] [file ...]</p><pre><code> Options:
    -help               see this summary
    -man                view man page for perl-reversion
    -bump               make the smallest possible increment
    -bump-revision      increment the specified version component
    -bump-version
    -bump-subversion
    -bump-alpha
    -set &lt;version&gt;      set the project version number
    -current &lt;version&gt;  specify the current version
    -dskip              specify a directory not to searched
                        you can specify this multiple times
    -normal             print current version in a specific format OR
    -numify             force versions to be a specific format,
    -stringify          with -set or -bump
    -dryrun             just go through the motions, but don't
                        actually save files</code></pre><h2>DESCRIPTION</h2>
<p>A typical distribution of a Perl module has embedded version numbers is a number of places. Typically the version will be mentioned in the README file and in each module's source. For a module the version may appear twice: once in the code and once in the pod.</p>
<p>This script makes it possible to update all of these version numbers with a simple command.</p>
<p>To update the version numbers of specific files name them on the command line. Any directories will be recursively expanded.</p>
<p>If used with no filename arguments perl-reversion will attempt to update README and any files below lib/ in the current project.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-bump&quot;</dt> 
<dd>Attempt to make the smallest possible increment to the version. The least significant part of the version string is incremented.  <pre>    1       =&gt;  2
    1.1     =&gt;  1.2
    1.1.1   =&gt;  1.1.2
    1.1.1_1 =&gt;  1.1.1_2
    </pre> </dd> 
<dt>&quot;-bump-revision&quot;</dt> 
 
<dt>&quot;-bump-version&quot;</dt> 
 
<dt>&quot;-bump-subversion&quot;</dt> 
 
<dt>&quot;-bump-alpha&quot;</dt> 
<dd>Increment the specified version component. Like the &quot;inc_*&quot; methods of Perl::Version, incrementing a component sets all components to the right of it to zero.</dd> 
<dt>&quot;-set &lt;version&gt;&quot;</dt> 
<dd>Set the version to the specified value. Unless the &quot;-normal&quot; option is also specified the format of each individual version string will be preserved.</dd> 
<dt>&quot;-current &lt;version&gt;&quot;</dt> 
<dd>Specify the current version. Only matching version strings will be updated.</dd> 
<dt>&quot;-dskip &lt;dir&gt;&quot;</dt> 
<dd>Specify the directory dir not to search. This option can be selected multiple times.</dd> 
<dt>&quot;-normal&quot;</dt> 
 
<dt>&quot;-numify&quot;</dt> 
 
<dt>&quot;-stringify&quot;</dt> 
<dd>Use a specific formatting, as in &quot;Formatting&quot; in Perl::Version. <p>Alone, these options control how the current (found) version is displayed.</p> <p>With &quot;-bump&quot; or &quot;-set&quot;, also update version strings to have the given formatting, regardless of the version format passed to &quot;-set&quot; or the current version (for &quot;-bump&quot;).</p> <p>If none of these options are specified, perl-reversion will preserve the formatting of each individual version string (the same as &quot;-stringify&quot;).</p> </dd> 
<dt>&quot;-dryrun&quot;</dt> 
<dd>If set, perl-reversion will not save files. Use this to see what gets changed before it actually happens.</dd>
</dl> <h2>SOURCE</h2>
<p>The source is available at:</p>

<pre>        https://github.com/briandfoy/perl-version
</pre> <h2>AUTHOR</h2>
<p>Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;</p>
<p>Currently maintained by brian d foy.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Andy Armstrong &quot;&lt;andy@hexten.net&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
