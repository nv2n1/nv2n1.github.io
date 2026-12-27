---
title: "CPAN::Meta::History::Meta_1_4(3)"
name: "cpan-meta-history-meta_1_4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-history-meta_1_4/"
description: "CPAN::Meta::History::Meta_1_4 – Version 1.4 metadata specification for META.yml"
---

<p>CPAN::Meta::History::Meta_1_4 – Version 1.4 metadata specification for META.yml</p> <h2>PREFACE</h2>
<p>This is a historical copy of the version 1.4 specification for <i>META.yml</i> files, copyright by Ken Williams and licensed under the same terms as Perl itself.</p>
<p>Modifications from the original:</p>
<ul> <li>Various spelling corrections</li> <li>Include list of valid licenses from Module::Build 0.2807 rather than linking to the module, with minor updates to text and links to reflect versions at the time of publication.</li> <li>Fixed some dead links to point to active resources.</li>
</ul> <h2>SYNOPSIS</h2>
<pre><code> --- #YAML:1.0
 name: Module-Build
 abstract: Build and install Perl modules
 version: 0.20
 author:
   - Ken Williams &lt;kwilliams@cpan.org&gt;
 license: perl
 distribution_type: module
 requires:
   Config: 0
   Cwd: 0
   Data::Dumper: 0
   ExtUtils::Install: 0
   File::Basename: 0
   File::Compare: 0
   File::Copy: 0
   File::Find: 0
   File::Path: 0
   File::Spec: 0
   IO::File: 0
   perl: 5.005_03
 recommends:
   Archive::Tar: 1.00
   ExtUtils::Install: 0.3
   ExtUtils::ParseXS: 2.02
   Pod::Text: 0
   YAML: 0.35
 build_requires:
   Test: 0
 resources:
   license: http://dev.perl.org/licenses/
 meta-spec:
   version: 1.4
   url: http://module-build.sourceforge.net/META-spec-v1.3.html
 generated_by: Module::Build version 0.20</code></pre><h2>DESCRIPTION</h2>
<p>This document describes version 1.4 of the <i>META.yml</i> specification.</p>
<p>The <i>META.yml</i> file describes important properties of contributed Perl distributions such as the ones found on CPAN. It is typically created by tools like Module::Build, Module::Install, and ExtUtils::MakeMaker.</p>
<p>The fields in the <i>META.yml</i> file are meant to be helpful for people maintaining module collections (like CPAN), for people writing installation tools (like CPAN.pm or CPANPLUS), or just for people who want to know some stuff about a distribution before downloading it and starting to install it.</p>
<p><i>Note: The latest stable version of this specification can always be</i> <i>found at &lt;http://module-build.sourceforge.net/META-spec-current.html&gt;,</i> <i>and the latest development version (which may include things that</i> <i>won't make it into the stable version) can always be found at</i> <i>&lt;http://module-build.sourceforge.net/META-spec-blead.html&gt;.</i></p> <h2>FORMAT</h2>
<p><i>META.yml</i> files are written in the YAML format (see &lt;http://www.yaml.org/&gt;).</p>
<p>See the following links to learn why we chose YAML instead of, say, XML or Data::Dumper:</p>
<ul> <li>Module::Build design plans &lt;http://www.nntp.perl.org/group/perl.makemaker/2002/04/msg407.html&gt;</li> <li>Not keen on YAML &lt;http://www.nntp.perl.org/group/perl.module-authors/2003/11/msg1353.html&gt;</li> <li>META Concerns &lt;http://www.nntp.perl.org/group/perl.module-authors/2003/11/msg1385.html&gt;</li>
</ul> <h2>TERMINOLOGY</h2>
<dl> 
<dt>distribution</dt> 
<dd>This is the primary object described by the <i>META.yml</i> specification. In the context of this document it usually refers to a collection of modules, scripts, and/or documents that are distributed together for other developers to use. Examples of distributions are &quot;Class-Container&quot;, &quot;libwww-perl&quot;, or &quot;DBI&quot;.</dd> 
<dt>module</dt> 
<dd>This refers to a reusable library of code typically contained in a single file. Currently, we primarily talk of perl modules, but this specification should be open enough to apply to other languages as well (ex. python, ruby). Examples of modules are &quot;Class::Container&quot;, &quot;LWP::Simple&quot;, or &quot;DBD::File&quot;.</dd>
</dl> <h2>HEADER</h2>
<p>The first line of a <i>META.yml</i> file should be a valid YAML document header like &quot;--- #YAML:1.0&quot;.</p> <h2>FIELDS</h2>
<p>The rest of the <i>META.yml</i> file is one big YAML mapping whose keys are described here.</p> <h3>meta-spec</h3>
<p>Example:</p>

<pre> meta-spec:
   version: 1.4
   url: http://module-build.sourceforge.net/META-spec-v1.3.html
</pre>
<p>(Spec 1.1) [required] {URL} This field indicates the location of the version of the META.yml specification used.</p> <h3>name</h3>
<p>Example:</p>

<pre>  name: Module-Build
</pre>
<p>(Spec 1.0) [required] {string} The name of the distribution which is often created by taking the &quot;main module&quot; in the distribution and changing &quot;::&quot; to &quot;-&quot;. Sometimes it's completely different, however, as in the case of the libwww-perl distribution (see &lt;http://search.cpan.org/dist/libwww-perl/&gt;).</p> <h3>version</h3>
<p>Example:</p>

<pre>  version: 0.20
</pre>
<p>(Spec 1.0) [required] {version} The version of the distribution to which the <i>META.yml</i> file refers.</p> <h3>abstract</h3>
<p>Example:</p>

<pre>  abstract: Build and install Perl modules.
</pre>
<p>(Spec 1.1) [required] {string} A short description of the purpose of the distribution.</p> <h3>author</h3>
<p>Example:</p>

<pre>  author:
    - Ken Williams &lt;kwilliams@cpan.org&gt;
</pre>
<p>(Spec 1.1) [required] {list of strings} A YAML sequence indicating the author(s) of the distribution. The preferred form is author-name &lt;email-address&gt;.</p> <h3>license</h3>
<p>Example:</p>

<pre>  license: perl
</pre>
<p>(Spec 1.0) [required] {string} The license under which this distribution may be used and redistributed.</p>
<p>Must be one of the following licenses:</p>
<dl> 
<dt>apache</dt> 
<dd>The distribution is licensed under the Apache Software License version 1.1 (&lt;http://opensource.org/licenses/Apache-1.1&gt;).</dd> 
<dt>artistic</dt> 
<dd>The distribution is licensed under the Artistic License version 1, as specified by the Artistic file in the standard perl distribution (&lt;http://opensource.org/licenses/Artistic-Perl-1.0&gt;).</dd> 
<dt>bsd</dt> 
<dd>The distribution is licensed under the BSD 3-Clause License (&lt;http://opensource.org/licenses/BSD-3-Clause&gt;).</dd> 
<dt>gpl</dt> 
<dd>The distribution is distributed under the terms of the GNU General Public License version 2 (&lt;http://opensource.org/licenses/GPL-2.0&gt;).</dd> 
<dt>lgpl</dt> 
<dd>The distribution is distributed under the terms of the GNU Lesser General Public License version 2 (&lt;http://opensource.org/licenses/LGPL-2.1&gt;).</dd> 
<dt>mit</dt> 
<dd>The distribution is licensed under the MIT License (&lt;http://opensource.org/licenses/MIT&gt;).</dd> 
<dt>mozilla</dt> 
<dd>The distribution is licensed under the Mozilla Public License. (&lt;http://opensource.org/licenses/MPL-1.0&gt; or &lt;http://opensource.org/licenses/MPL-1.1&gt;)</dd> 
<dt>open_source</dt> 
<dd>The distribution is licensed under some other Open Source Initiative-approved license listed at &lt;http://www.opensource.org/licenses/&gt;.</dd> 
<dt>perl</dt> 
<dd>The distribution may be copied and redistributed under the same terms as perl itself (this is by far the most common licensing option for modules on CPAN). This is a dual license, in which the user may choose between either the GPL or the Artistic license.</dd> 
<dt>restrictive</dt> 
<dd>The distribution may not be redistributed without special permission from the author and/or copyright holder.</dd> 
<dt>unrestricted</dt> 
<dd>The distribution is licensed under a license that is not approved by www.opensource.org &lt;http://www.opensource.org/&gt; but that allows distribution without restrictions.</dd>
</dl> <h3>distribution_type</h3>
<p>Example:</p>

<pre>  distribution_type: module
</pre>
<p>(Spec 1.0) [optional] {string} What kind of stuff is contained in this distribution. Most things on CPAN are &quot;module&quot;s (which can also mean a collection of modules), but some things are &quot;script&quot;s.</p>
<p>Unfortunately this field is basically meaningless, since many distributions are hybrids of several kinds of things, or some new thing, or subjectively different in focus depending on who's using them. Tools like Module::Build and MakeMaker will likely stop generating this field.</p> <h3>requires</h3>
<p>Example:</p>

<pre>  requires:
    Data::Dumper: 0
    File::Find: 1.03
</pre>
<p>(Spec 1.0) [optional] {map} A YAML mapping indicating the Perl prerequisites this distribution requires for proper operation. The keys are the names of the prerequisites (module names or 'perl'), and the values are version specifications as described in VERSION SPECIFICATIONS.</p> <h3>recommends</h3>
<p>Example:</p>

<pre>  recommends:
    Data::Dumper: 0
    File::Find: 1.03
</pre>
<p>(Spec 1.0) [optional] {map} A YAML mapping indicating the Perl prerequisites this distribution recommends for enhanced operation. The keys are the names of the prerequisites (module names or 'perl'), and the values are version specifications as described in VERSION SPECIFICATIONS.</p>
<p><i>ALTERNATIVE: It may be desirable to present to the user which</i> <i>features depend on which modules so they can make an informed decision</i> <i>about which recommended modules to install.</i></p>
<p>Example:</p>

<pre>  optional_features:
    foo:
      description: Provides the ability to blah.
      requires:
        Data::Dumper: 0
        File::Find: 1.03
</pre>
<p><i>(Spec 1.1) [optional] {map} A YAML mapping of names for optional features</i> <i>which are made available when its requirements are met. For each</i> <i>feature a description is provided along with any of &quot;requires&quot;,</i> <i>&quot;build_requires&quot;, and &quot;conflicts&quot;, which have the same meaning in</i> <i>this subcontext as described elsewhere in this document.</i></p> <h3>build_requires</h3>
<p>Example:</p>

<pre>  build_requires:
    Data::Dumper: 0
    File::Find: 1.03
</pre>
<p>(Spec 1.0) [optional] {map} A YAML mapping indicating the Perl prerequisites required for building and/or testing of this distribution. The keys are the names of the prerequisites (module names or 'perl'), and the values are version specifications as described in &quot;VERSION SPECIFICATIONS&quot;. These dependencies are not required after the distribution is installed.</p> <h3>configure_requires</h3>
<p>Example:</p>

<pre>  configure_requires:
    Module::Build: 0.2809
    Data::Dumper: 0
    File::Find: 1.03
</pre>
<p>(Spec 1.4) [optional] {map} A YAML mapping indicating the Perl prerequisites required before configuring this distribution. The keys are the names of the prerequisites (module names or 'perl'), and the values are version specifications as described in &quot;VERSION SPECIFICATIONS&quot;. These dependencies are not required after the distribution is installed.</p> <h3>conflicts</h3>
<p>Example:</p>

<pre>  conflicts:
    Data::Dumper: 0
    File::Find: 1.03
</pre>
<p>(Spec 1.0) [optional] {map} A YAML mapping indicating any items that cannot be installed while this distribution is installed. This is a pretty uncommon situation. The keys for &quot;conflicts&quot; are the item names (module names or 'perl'), and the values are version specifications as described in &quot;VERSION SPECIFICATIONS&quot;.</p> <h3>dynamic_config</h3>
<p>Example:</p>

<pre>  dynamic_config: 0
</pre>
<p>(Spec 1.0) [optional] {boolean} A boolean flag indicating whether a <i>Build.PL</i> or <i>Makefile.PL</i> (or similar) must be executed when building this distribution, or whether it can be built, tested and installed solely from consulting its metadata file. The main reason to set this to a true value is that your module performs some dynamic configuration (asking questions, sensing the environment, etc.) as part of its build/install process.</p>
<p>Currently Module::Build doesn't actually do anything with this flag - it's probably going to be up to higher-level tools like CPAN to do something useful with it. It can potentially bring lots of security, packaging, and convenience improvements.</p>
<p>If this field is omitted, it defaults to 1 (true).</p> <h3>private</h3>
<p><i>(Deprecated)</i> (Spec 1.0) [optional] {map} This field has been renamed to &quot;no_index&quot;. See below.</p> <h3>provides</h3>
<p>Example:</p>

<pre>  provides:
    Foo::Bar:
      file: lib/Foo/Bar.pm
      version: 0.27_02
    Foo::Bar::Blah:
      file: lib/Foo/Bar/Blah.pm
    Foo::Bar::Baz:
      file: lib/Foo/Bar/Baz.pm
      version: 0.3
</pre>
<p>(Spec 1.1) [optional] {map} A YAML mapping that describes all packages provided by this distribution. This information can be (and, in some cases, is) used by distribution and automation mechanisms like PAUSE, CPAN, and search.cpan.org to build indexes saying in which distribution various packages can be found.</p>
<p>When using tools like Module::Build that can generate the &quot;provides&quot; mapping for your distribution automatically, make sure you examine what it generates to make sure it makes sense - indexers will usually trust the &quot;provides&quot; field if it's present, rather than scanning through the distribution files themselves to figure out packages and versions. This is a good thing, because it means you can use the &quot;provides&quot; field to tell the indexers precisely what you want indexed about your distribution, rather than relying on them to essentially guess what you want indexed.</p> <h3>no_index</h3>
<p>Example:</p>

<pre>  no_index:
    file:
    - My/Module.pm
    directory:
    - My/Private
    package:
    - My::Module::Stuff
    namespace:
    - My::Module::Stuff
</pre>
<p>(Spec 1.1) [optional] {map} A YAML mapping that describes any files, directories, packages, and namespaces that are private (i.e. implementation artifacts) that are not of interest to searching and indexing tools. This is useful when no &quot;provides&quot; field is present.</p>
<p>For example, &lt;http://search.cpan.org/&gt; excludes items listed in &quot;no_index&quot; when searching for POD, meaning files in these directories will not converted to HTML and made public - which is useful if you have example or test PODs that you don't want the search engine to go through.</p>
<p><i>file</i></p>
<p>(Spec 1.1) [optional] Exclude any listed file(s).</p>
<p><i>directory</i></p>
<p>(Spec 1.1) [optional] Exclude anything below the listed directory(ies).</p>
<p>[Note: previous editions of the spec had &quot;dir&quot; instead of &quot;directory&quot;, but I think MakeMaker and various users started using &quot;directory&quot;, so in deference we switched to that.]</p>
<p><i>package</i></p>
<p>(Spec 1.1) [optional] Exclude the listed package(s).</p>
<p><i>namespace</i></p>
<p>(Spec 1.1) [optional] Excludes anything below the listed namespace(s), but <i>not</i> the listed namespace(s) its self.</p> <h3>keywords</h3>
<p>Example:</p>

<pre>  keywords:
    - make
    - build
    - install
</pre>
<p>(Spec 1.1) [optional] {list} A sequence of keywords/phrases that describe this distribution.</p> <h3>resources</h3>
<p>Example:</p>

<pre>  resources:
    license: http://dev.perl.org/licenses/
    homepage: http://sourceforge.net/projects/module-build
    bugtracker: http://rt.cpan.org/NoAuth/Bugs.html?Dist=Module-Build
    repository: http://sourceforge.net/cvs/?group_id=45731
    MailingList: http://lists.sourceforge.net/lists/listinfo/module-build-general
</pre>
<p>(Spec 1.1) [optional] {map} A mapping of any URL resources related to this distribution. All-lower-case keys, such as &quot;homepage&quot;, &quot;license&quot;, and &quot;bugtracker&quot;, are reserved by this specification, as they have &quot;official&quot; meanings defined here in this specification. If you'd like to add your own &quot;special&quot; entries (like the &quot;MailingList&quot; entry above), use at least one upper-case letter.</p>
<p>The current set of official keys is:</p>
<dl> 
<dt>homepage</dt> 
<dd>The official home of this project on the web.</dd> 
<dt>license</dt> 
<dd>An URL for an official statement of this distribution's license.</dd> 
<dt>bugtracker</dt> 
<dd>An URL for a bug tracker (e.g. Bugzilla or RT queue) for this project.</dd>
</dl> <h3>generated_by</h3>
<p>Example:</p>

<pre>  generated_by: Module::Build version 0.20
</pre>
<p>(Spec 1.0) [required] {string} Indicates the tool that was used to create this <i>META.yml</i> file. It's good form to include both the name of the tool and its version, but this field is essentially opaque, at least for the moment. If <i>META.yml</i> was generated by hand, it is suggested that the author be specified here.</p>
<p>[Note: My <i>meta_stats.pl</i> script which I use to gather statistics regarding <i>META.yml</i> usage prefers the form listed above, i.e. it splits on /\s+version\s+/ taking the first field as the name of the tool that generated the file and the second field as version of that tool. RWS]</p> <h2>VERSION SPECIFICATIONS</h2>
<p>Some fields require a version specification (ex. &quot;requires&quot;, &quot;recommends&quot;, &quot;build_requires&quot;, etc.) to indicate the particular version(s) of some other module that may be required as a prerequisite. This section details the version specification formats that are currently supported.</p>
<p>The simplest format for a version specification is just the version number itself, e.g. 2.4. This means that <b>at least</b> version 2.4 must be present. To indicate that <b>any</b> version of a prerequisite is okay, even if the prerequisite doesn't define a version at all, use the version 0.</p>
<p>You may also use the operators &lt; (less than), &lt;= (less than or equal), &gt; (greater than), &gt;= (greater than or equal), == (equal), and != (not equal). For example, the specification &lt; 2.0 means that any version of the prerequisite less than 2.0 is suitable.</p>
<p>For more complicated situations, version specifications may be AND-ed together using commas. The specification &gt;= 1.2, != 1.5, &lt; 2.0 indicates a version that must be <b>at least</b> 1.2, <b>less than</b> 2.0, and <b>not equal to</b> 1.5.</p> <h2>SEE ALSO</h2>
<p>CPAN &lt;http://www.cpan.org/&gt;</p>
<p>CPAN.pm</p>
<p>CPANPLUS</p>
<p>Data::Dumper</p>
<p>ExtUtils::MakeMaker</p>
<p>Module::Build</p>
<p>Module::Install</p>
<p>XML &lt;http://www.w3.org/XML/&gt;</p>
<p>YAML &lt;http://www.yaml.org/&gt;</p> <h2>HISTORY</h2>
<dl> 
<dt>March 14, 2003 (Pi day)</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Created version 1.0 of this document.</dd>
</dl> 
<dl> 
<dt>May 8, 2003</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Added the &quot;dynamic_config&quot; field, which was missing from the initial version.</dd>
</dl> 
<dl> 
<dt>November 13, 2003</dt> 

</dl> <ul> <li>Added more YAML rationale articles.</li> <li>Fixed existing link to YAML discussion thread to point to new &lt;http://nntp.x.perl.org/group/&gt; site.</li> <li>Added and deprecated the &quot;private&quot; field.</li> <li>Added &quot;abstract&quot;, &quot;configure&quot;, &quot;requires_packages&quot;, &quot;requires_os&quot;, &quot;excludes_os&quot;, and &quot;no_index&quot; fields.</li> <li>Bumped version.</li>
</ul> 
<dl> 
<dt>November 16, 2003</dt> 

</dl> <ul> <li>Added &quot;generation&quot;, &quot;authored_by&quot; fields.</li> <li>Add alternative proposal to the &quot;recommends&quot; field.</li> <li>Add proposal for a &quot;requires_build_tools&quot; field.</li>
</ul> 
<dl> 
<dt>December 9, 2003</dt> 

</dl> <ul> <li>Added link to latest version of this specification on CPAN.</li> <li>Added section &quot;VERSION SPECIFICATIONS&quot;.</li> <li>Chang name from Module::Build::META-spec to CPAN::META::Specification.</li> <li>Add proposal for &quot;auto_regenerate&quot; field.</li>
</ul> 
<dl> 
<dt>December 15, 2003</dt> 

</dl> <ul> <li>Add &quot;index&quot; field as a compliment to &quot;no_index&quot;</li> <li>Add &quot;keywords&quot; field as a means to aid searching distributions.</li> <li>Add &quot;TERMINOLOGY&quot; section to explain certain terms that may be ambiguous.</li>
</ul> 
<dl> 
<dt>July 26, 2005</dt> 

</dl> <ul> <li>Removed a bunch of items (generation, requires_build_tools, requires_packages, configure, requires_os, excludes_os, auto_regenerate) that have never actually been supported, but were more like records of brainstorming.</li> <li>Changed &quot;authored_by&quot; to &quot;author&quot;, since that's always been what it's actually called in actual <i>META.yml</i> files.</li> <li>Added the &quot;==&quot; operator to the list of supported version-checking operators.</li> <li>Noted that the &quot;distribution_type&quot; field is basically meaningless, and shouldn't really be used.</li> <li>Clarified &quot;dynamic_config&quot; a bit.</li>
</ul> 
<dl> 
<dt>August 23, 2005</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Removed the name &quot;CPAN::META::Specification&quot;, since that implies a module that doesn't actually exist.</dd>
</dl> 
<dl> 
<dt>June 12, 2007</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Added &quot;configure_requires&quot;.</dd>
</dl>
