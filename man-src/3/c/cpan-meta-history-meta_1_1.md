---
title: "CPAN::Meta::History::Meta_1_1(3)"
name: "cpan-meta-history-meta_1_1"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-history-meta_1_1/"
description: "CPAN::Meta::History::Meta_1_1 – Version 1.1 metadata specification for META.yml"
---

<p>CPAN::Meta::History::Meta_1_1 – Version 1.1 metadata specification for META.yml</p> <h2>PREFACE</h2>
<p>This is a historical copy of the version 1.1 specification for <i>META.yml</i> files, copyright by Ken Williams and licensed under the same terms as Perl itself.</p>
<p>Modifications from the original:</p>
<ul> <li>Conversion from the original HTML to POD format</li> <li>Include list of valid licenses from Module::Build 0.18 rather than linking to the module, with minor updates to text and links to reflect versions at the time of publication.</li> <li>Fixed some dead links to point to active resources.</li>
</ul> <h2>DESCRIPTION</h2>
<p>This document describes version 1.1 of the <i>META.yml</i> specification.</p>
<p>The <i>META.yml</i> file describes important properties of contributed Perl distributions such as the ones found on CPAN &lt;http://www.cpan.org&gt;. It is typically created by tools like Module::Build and ExtUtils::MakeMaker.</p>
<p>The fields in the <i>META.yml</i> file are meant to be helpful to people maintaining module collections (like CPAN), for people writing installation tools (like CPAN or CPANPLUS), or just people who want to know some stuff about a distribution before downloading it and starting to install it.</p> <h2>Format</h2>
<p><i>META.yml</i> files are written in the YAML &lt;http://www.yaml.org/&gt; format. The reasons we chose YAML instead of, say, XML or Data::Dumper are discussed in this thread &lt;http://www.nntp.perl.org/group/perl.makemaker/2002/04/msg406.html&gt; on the MakeMaker mailing list.</p>
<p>The first line of a <i>META.yml</i> file should be a valid YAML document header &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-document&gt; like &quot;--- #YAML:1.0&quot;</p> <h2>Fields</h2>
<p>The rest of the META.yml file is one big YAML mapping &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-mapping&gt;, whose keys are described here.</p>
<dl> 
<dt>name</dt> 
<dd>Example: &quot;Module-Build&quot; <p>The name of the distribution. Often created by taking the &quot;main module&quot; in the distribution and changing &quot;::&quot; to &quot;-&quot;. Sometimes it's completely different, however, as in the case of the libwww-perl &lt;http://search.cpan.org/author/GAAS/libwww-perl/&gt; distribution.</p> </dd> 
<dt>version</dt> 
<dd>Example: 0.16 <p>The version of the distribution to which the META.yml file refers. This is a mandatory field.</p> <p>The version is essentially an arbitrary string, but <i>must</i> be only ASCII characters, and <i>strongly should</i> be of the format integer-dot-digit-digit, i.e. 25.57, optionally followed by underscore-digit-digit, i.e. &quot;25.57_04&quot;.</p> <p>The standard tools that deal with module distribution (PAUSE, CPAN, etc.) form an identifier for each distribution by joining the 'name' and 'version' attributes with a dash (&quot;-&quot;) character. Tools who are prepared to deal with distributions that have no version numbers generally omit the dash as well.</p> </dd> 
<dt>license</dt> 
<dd>Example: &quot;perl&quot; <p>a descriptive term for the licenses ... not authoritative, but must be consistent with licensure statements in the READMEs, documentation, etc.</p> <p>The license under which this distribution may be used and redistributed.</p> <p>Must be one of the following licenses:</p> </dd>
</dl> <dl> 
<dt>perl</dt> 
<dd>The distribution may be copied and redistributed under the same terms as perl itself (this is by far the most common licensing option for modules on CPAN). This is a dual license, in which the user may choose between either the GPL version 1 or the Artistic version 1 license.</dd> 
<dt>gpl</dt> 
<dd>The distribution is distributed under the terms of the GNU General Public License version 2 (&lt;http://opensource.org/licenses/GPL-2.0&gt;).</dd> 
<dt>lgpl</dt> 
<dd>The distribution is distributed under the terms of the GNU Lesser General Public License version 2 (&lt;http://opensource.org/licenses/LGPL-2.1&gt;).</dd> 
<dt>artistic</dt> 
<dd>The distribution is licensed under the Artistic License version 1, as specified by the Artistic file in the standard perl distribution (&lt;http://opensource.org/licenses/Artistic-Perl-1.0&gt;).</dd> 
<dt>bsd</dt> 
<dd>The distribution is licensed under the BSD 3-Clause License (&lt;http://opensource.org/licenses/BSD-3-Clause&gt;).</dd> 
<dt>open_source</dt> 
<dd>The distribution is licensed under some other Open Source Initiative-approved license listed at &lt;http://www.opensource.org/licenses/&gt;.</dd> 
<dt>unrestricted</dt> 
<dd>The distribution is licensed under a license that is <b>not</b> approved by www.opensource.org &lt;http://www.opensource.org/&gt; but that allows distribution without restrictions.</dd> 
<dt>restrictive</dt> 
<dd>The distribution may not be redistributed without special permission from the author and/or copyright holder.</dd>
</dl> 
<dl> 
<dt>license_uri</dt> 
<dd>This should contain a URI where the exact terms of the license may be found. <p>(change &quot;unrestricted&quot; to &quot;redistributable&quot;?)</p> </dd> 
<dt>distribution_type</dt> 
<dd>Example: &quot;module&quot; <p>What kind of stuff is contained in this distribution. Most things on CPAN are &quot;module&quot;s (which can also mean a collection of modules), but some things are &quot;script&quot;s.</p> <p>This field is basically meaningless, and tools (like Module::Build or MakeMaker) will likely stop generating it in the future.</p> </dd> 
<dt>private</dt> 
<dd>WTF is going on here? <p>index_ignore: any application that indexes the contents of distributions (PAUSE, search.cpan.org) ought to ignore the items (packages, files, directories, namespace hierarchies).</p> </dd> 
<dt>requires</dt> 
<dd>Example:  <pre>  Data::Dumper: 0
  File::Find: 1.03
    </pre> <p>A YAML mapping &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-mapping&gt; indicating the Perl modules this distribution requires for proper operation. The keys are the module names, and the values are version specifications as described in the documentation for Module::Build's &quot;requires&quot; parameter.</p> <p><i>Note: the exact nature of the fancy specifications like</i> <i></i><i>&quot;&gt;= 1.2, != 1.5, &lt; 2.0&quot;</i><i> is subject to</i> <i>change. Advance notice will be given here. The simple specifications</i> <i>like </i><i>&quot;1.2&quot;</i><i> will not change in format.</i></p> </dd> 
<dt>recommends</dt> 
<dd>Example:  <pre>  Data::Dumper: 0
  File::Find: 1.03
    </pre> <p>A YAML mapping &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-mapping&gt; indicating the Perl modules this distribution recommends for enhanced operation.</p> </dd> 
<dt>build_requires</dt> 
<dd>Example:  <pre>  Data::Dumper: 0
  File::Find: 1.03
    </pre> <p>A YAML mapping &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-mapping&gt; indicating the Perl modules required for building and/or testing of this distribution. These dependencies are not required after the module is installed.</p> </dd> 
<dt>conflicts</dt> 
<dd>Example:  <pre>  Data::Dumper: 0
  File::Find: 1.03
    </pre> <p>A YAML mapping &lt;http://yaml.org/spec/history/2002-10-31.html#syntax-mapping&gt; indicating the Perl modules that cannot be installed while this distribution is installed. This is a pretty uncommon situation.</p> <p>- possibly separate out test-time prereqs, complications include: can tests be meaningfully preserved for later running? are test-time prereqs in addition to build-time, or exclusive?</p> <p>- make official location for installed *distributions*, which can contain tests, etc.</p> </dd> 
<dt>dynamic_config</dt> 
<dd>Example: 0 <p>A boolean flag indicating whether a <i>Build.PL</i> or <i>Makefile.PL</i> (or similar) must be executed, or whether this module can be built, tested and installed solely from consulting its metadata file. The main reason to set this to a true value if that your module performs some dynamic configuration (asking questions, sensing the environment, etc.) as part of its build/install process.</p> <p>Currently Module::Build doesn't actually do anything with this flag - it's probably going to be up to higher-level tools like CPAN.pm to do something useful with it. It can potentially bring lots of security, packaging, and convenience improvements.</p> </dd> 
<dt>generated_by</dt> 
<dd>Example: &quot;Module::Build version 0.16&quot; <p>Indicates the tool that was used to create this <i>META.yml</i> file. It's good form to include both the name of the tool and its version, but this field is essentially opaque, at least for the moment.</p> </dd>
</dl> <h3>Ingy's suggestions</h3>
<dl> 
<dt>short_description</dt> 
<dd>add as field, containing abstract, maximum 80 characters, suggested minimum 40 characters</dd> 
<dt>description</dt> 
<dd>long version of abstract, should add?</dd> 
<dt>maturity</dt> 
<dd>alpha, beta, gamma, mature, stable</dd> 
<dt>author_id, owner_id</dt> 
 
<dt>categorization, keyword, chapter_id</dt> 
 
<dt>URL for further information</dt> 
<dd>could default to search.cpan.org on PAUSE</dd> 
<dt>namespaces</dt> 
<dd>can be specified for single elements by prepending dotted-form, i.e. &quot;com.example.my_application.my_property&quot;. Default namespace for META.yml is probably &quot;org.cpan.meta_author&quot; or something. Precedent for this is Apple's Carbon namespaces, I think.</dd>
</dl> <h2>History</h2>
<ul> <li><b>March 14, 2003</b> (Pi day) - created version 1.0 of this document.</li> <li><b>May 8, 2003</b> - added the &quot;dynamic_config&quot; field, which was missing from the initial version.</li>
</ul>
