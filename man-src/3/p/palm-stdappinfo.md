---
title: "Palm::StdAppInfo(3)"
name: "palm-stdappinfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-stdappinfo/"
description: "Palm::StdAppInfo – Handle standard AppInfo blocks in Palm OS PDBs"
---

<p>Palm::StdAppInfo – Handle standard AppInfo blocks in Palm OS PDBs</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::StdAppInfo, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<p>Usually:</p><pre><code>    package MyPDBHandler;
    use Palm::StdAppInfo();             # Note the parentheses
    @ISA = qw( Palm::StdAppInfo );
    use constant APPINFO_PADDING = 1;
    sub ParseAppInfoBlock {
        my $self = shift;
        my $data = shift;
        my $appinfo = {};
        &amp;Palm::StdAppInfo::parse_StdAppInfo($appinfo, $data);
        $app_specific_data = $appinfo-&gt;{other};
    }
    sub PackAppInfoBlock {
        my $self = shift;
        my $retval;
        $self-&gt;{appinfo}{other} = &lt;pack application-specific data&gt;;
        $retval = &amp;Palm::StdAppInfo::pack_StdAppInfo($self-&gt;{appinfo});
        return $retval;
    }</code></pre><p>Or as a standalone "PDB" helper class:</p><pre><code>    use Palm::StdAppInfo;</code></pre><h2>DESCRIPTION</h2>
<p>Many Palm applications use a common format for keeping track of categories. The &quot;Palm::StdAppInfo&quot; class deals with this common format:</p>

<pre>        $pdb = new Palm::PDB;
        $pdb-&gt;Load(&quot;myfile.pdb&quot;);
        @categories  = @{ $pdb-&gt;{appinfo}{categories} };
        $lastUniqueID =   $pdb-&gt;{appinfo}{lastUniqueID};
        $other        =   $pdb-&gt;{appinfo}{other};
</pre>
<p>where:</p>
<p>@categories is an array of references-to-hash:</p>
<dl> 
<dt>&quot;$cat = $categories[0];&quot;</dt> 
 
<dt>&quot;$cat-&gt;{name}&quot;</dt> 
<dd>The name of the category, a string of at most 16 characters.</dd> 
<dt>&quot;$cat-&gt;{id}&quot;</dt> 
<dd>The category ID, an integer in the range 0-255. Each category has a unique ID. By convention, 0 is reserved for the &quot;Unfiled&quot; category; IDs assigned by the Palm are in the range 1-127, and IDs assigned by the desktop are in the range 128-255.</dd> 
<dt>&quot;$cat-&gt;{renamed}&quot;</dt> 
<dd>A boolean. This field is true iff the category has been renamed since the last sync.</dd>
</dl>
<p>$lastUniqueID is (I think) the last category ID that was assigned.</p>
<p>$other is any data that follows the category list in the AppInfo block. If you're writing a helper class for a PDB that includes a category list, you should parse this field to get any data that follows the category list; you should also make sure that this field is initialized before you call &amp;Palm::StdAppInfo::pack_AppInfo.</p> <h3>APPINFO_PADDING</h3>
<p>Normally, the AppInfo block includes a byte of padding at the end, to bring its length to an even number. However, some databases use this byte for data.</p>
<p>If your database uses the padding byte for data, then your &amp;ParseAppInfoBlock method (see &quot;SYNOPSIS&quot;) should call &amp;parse_StdAppInfo with a true $nopadding argument.</p>
<p>If, for whatever reason, you wish to inherit &amp;StdAppInfo::ParseAppInfoBlock, then add</p>

<pre>    use constant APPINFO_PADDING =&gt; 0;
</pre>
<p>to your handler package, to tell it that the padding byte is really data.</p> <h2>FUNCTIONS</h2> <h3>seed_StdAppInfo</h3>
<pre>    &amp;Palm::StdAppInfo::seed_StdAppInfo(\%appinfo);
</pre>
<p>Creates the standard fields in an existing AppInfo hash. Usually used to ensure that a newly-created AppInfo block contains an initialized category array:</p>

<pre>        my $appinfo = {};
        &amp;Palm::StdAppInfo::seed_StdAppInfo($appinfo);
</pre>
<p>Note: this is not a method.</p> <h3>newStdAppInfo</h3>
<pre>    $appinfo = Palm::StdAppInfo-&gt;newStdAppInfo;
</pre>
<p>Like &quot;seed_StdAppInfo&quot;, but creates an AppInfo hash and returns a reference to it.</p> <h3>new</h3>
<pre>    $pdb = new Palm::StdAppInfo;
</pre>
<p>Create a new PDB, initialized with nothing but a standard AppInfo block.</p>
<p>There are very few reasons to use this, and even fewer good ones. If you're writing a helper class to parse some PDB format that contains a category list, then you should make that helper class a subclass of &quot;Palm::StdAppInfo&quot;.</p> <h3>parse_StdAppInfo</h3>
<pre>    $len = &amp;Palm::StdAppInfo::parse_StdAppInfo(\%appinfo, $data, $nopadding);
</pre>
<p>This function (this is not a method) is intended to be called from within a PDB helper class's &quot;ParseAppInfoBlock&quot; method.</p>
<p>&quot;parse_StdAppInfo()&quot; parses a standard AppInfo block from the raw data $data and fills in the fields in %appinfo. It returns the number of bytes parsed.</p>
<p>$nopadding is optional, and defaults to false. Normally, the AppInfo block includes a padding byte at the end. If $nopadding is true, then &amp;parse_StdAppInfo assumes that the padding byte is application data, and includes it in $appinfo{'other'}, so that the caller can parse it.</p> <h3>ParseAppInfoBlock</h3>
<pre>    $pdb = new Palm::StdAppInfo;
    $pdb-&gt;ParseAppInfoBlock($data);
</pre>
<p>If your application's AppInfo block contains standard category support and nothing else, you may choose to just inherit this method instead of writing your own &quot;ParseAppInfoBlock&quot; method. Otherwise, see the example in &quot;SYNOPSIS&quot;.</p> <h3>pack_StdAppInfo</h3>
<pre>    $data = &amp;Palm::StdAppInfo::pack_StdAppInfo(\%appinfo);
</pre>
<p>This function (this is not a method) is intended to be called from within a PDB helper class's &quot;PackAppInfoBlock&quot; method.</p>
<p>&quot;pack_StdAppInfo&quot; takes an AppInfo hash and packs it as a string of raw data that can be written to a PDB.</p>
<p>Note that if you're using this inside a helper class's &quot;PackAppInfoBlock&quot; method, you should make sure that $appinfo{other} is properly initialized before you call &amp;Palm::StdAppInfo::pack_StdAppInfo.</p>
<p>$nopadding is optional, and defaults to false. Normally, the AppInfo block includes a byte of padding at the end. If $nopadding is true, then &amp;pack_StdAppInfo doesn't include this byte of padding, so that the application can use it.</p> <h3>PackAppInfoBlock</h3>
<pre>    $pdb = new Palm::StdAppInfo;
    $data = $pdb-&gt;PackAppInfoBlock();
</pre>
<p>If your application's AppInfo block contains standard category support and nothing else, you may choose to just inherit this method instead of writing your own &quot;PackAppInfoBlock&quot; method. Otherwise, see the example in &quot;SYNOPSIS&quot;.</p> <h3>addCategory</h3>
<pre>    $pdb-&gt;addCategory($name [, $id [, $renamed]]);
</pre>
<p>Adds a category to $pdb.</p>
<p>The $name argument specifies the new category's name.</p>
<p>The optional $id argument specifies the new category's numeric ID; if omitted or undefined, &amp;addCategory will pick one.</p>
<p>The optional $renamed argument is a boolean value indicating whether the new category should be marked as having been modified. This defaults to true since, conceptually, &amp;addCategory doesn't really add a category: it finds one whose name happens to be empty, and renames it.</p>
<p>Returns a true value if successful, false otherwise. In case of failure, &amp;addCategory sets $Palm::StdAppInfo::error to an error message.</p> <h3>deleteCategory</h3>
<pre>    $pdb-&gt;deleteCategory($name);
</pre>
<p>Deletes the category with name $name. Actually, though, it doesn't delete the category: it just changes its name to the empty string, and marks the category as renamed.</p> <h3>renameCategory</h3>
<pre>    $pdb-&gt;renameCategory($oldname, $newname);
</pre>
<p>Renames the category named $oldname to $newname.</p>
<p>If successful, returns a true value. If there is no category named $oldname, returns a false value and sets $Palm::StdAppInfo::error to an error message.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::StdAppInfo requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
