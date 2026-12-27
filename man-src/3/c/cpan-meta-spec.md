---
title: "CPAN::Meta::Spec(3)"
name: "cpan-meta-spec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-spec/"
description: "CPAN::Meta::Spec – specification for CPAN distribution metadata"
---

<p>CPAN::Meta::Spec – specification for CPAN distribution metadata</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code>  my $distmeta = {
    name =&gt; 'Module-Build',
    abstract =&gt; 'Build and install Perl modules',
    description =&gt;  "Module::Build is a system for "
      . "building, testing, and installing Perl modules. "
      . "It is meant to ... blah blah blah ...",
    version  =&gt; '0.36',
    release_status =&gt; 'stable',
    author   =&gt; [
      'Ken Williams &lt;kwilliams@cpan.org&gt;',
      'Module-Build List &lt;module-build@perl.org&gt;', # additional contact
    ],
    license  =&gt; [ 'perl_5' ],
    prereqs =&gt; {
      runtime =&gt; {
        requires =&gt; {
          'perl'   =&gt; '5.006',
          'ExtUtils::Install' =&gt; '0',
          'File::Basename' =&gt; '0',
          'File::Compare'  =&gt; '0',
          'IO::File'   =&gt; '0',
        },
        recommends =&gt; {
          'Archive::Tar' =&gt; '1.00',
          'ExtUtils::Install' =&gt; '0.3',
          'ExtUtils::ParseXS' =&gt; '2.02',
        },
      },
      build =&gt; {
        requires =&gt; {
          'Test::More' =&gt; '0',
        },
      }
    },
    resources =&gt; {
      license =&gt; ['http://dev.perl.org/licenses/'],
    },
    optional_features =&gt; {
      domination =&gt; {
        description =&gt; 'Take over the world',
        prereqs     =&gt; {
          develop =&gt; { requires =&gt; { 'Genius::Evil'     =&gt; '1.234' } },
          runtime =&gt; { requires =&gt; { 'Machine::Weather' =&gt; '2.0'   } },
        },
      },
    },
    dynamic_config =&gt; 1,
    keywords =&gt; [ qw/ toolchain cpan dual-life / ],
    'meta-spec' =&gt; {
      version =&gt; '2',
      url     =&gt; 'https://metacpan.org/pod/CPAN::Meta::Spec',
    },
    generated_by =&gt; 'Module::Build version 0.36',
  };</code></pre><h2>DESCRIPTION</h2>
<p>This document describes version 2 of the CPAN distribution metadata specification, also known as the &quot;CPAN Meta Spec&quot;.</p>
<p>Revisions of this specification for typo corrections and prose clarifications may be issued as CPAN::Meta::Spec 2.<i>x</i>. These revisions will never change semantics or add or remove specified behavior.</p>
<p>Distribution metadata describe important properties of Perl distributions. Distribution building tools like Module::Build, Module::Install, ExtUtils::MakeMaker or Dist::Zilla should create a metadata file in accordance with this specification and include it with the distribution for use by automated tools that index, examine, package or install Perl distributions.</p> <h2>TERMINOLOGY</h2>
<dl> 
<dt>distribution</dt> 
<dd>This is the primary object described by the metadata. In the context of this document it usually refers to a collection of modules, scripts, and/or documents that are distributed together for other developers to use. Examples of distributions are &quot;Class-Container&quot;, &quot;libwww-perl&quot;, or &quot;DBI&quot;.</dd> 
<dt>module</dt> 
<dd>This refers to a reusable library of code contained in a single file. Modules usually contain one or more packages and are often referred to by the name of a primary package that can be mapped to the file name. For example, one might refer to &quot;File::Spec&quot; instead of <i>File/Spec.pm</i></dd> 
<dt>package</dt> 
<dd>This refers to a namespace declared with the Perl &quot;package&quot; statement. In Perl, packages often have a version number property given by the $VERSION variable in the namespace.</dd> 
<dt>consumer</dt> 
<dd>This refers to code that reads a metadata file, deserializes it into a data structure in memory, or interprets a data structure of metadata elements.</dd> 
<dt>producer</dt> 
<dd>This refers to code that constructs a metadata data structure, serializes into a bytestream and/or writes it to disk.</dd> 
<dt>must, should, may, etc.</dt> 
<dd>These terms are interpreted as described in IETF RFC 2119.</dd>
</dl> <h2>DATA TYPES</h2>
<p>Fields in the &quot;STRUCTURE&quot; section describe data elements, each of which has an associated data type as described herein. There are four primitive types: Boolean, String, List and Map. Other types are subtypes of primitives and define compound data structures or define constraints on the values of a data element.</p> <h3>Boolean</h3>
<p>A <i>Boolean</i> is used to provide a true or false value. It <b>must</b> be represented as a defined value that is either &quot;1&quot; or &quot;0&quot; or stringifies to those values.</p> <h3>String</h3>
<p>A <i>String</i> is data element containing a non-zero length sequence of Unicode characters, such as an ordinary Perl scalar that is not a reference.</p> <h3>List</h3>
<p>A <i>List</i> is an ordered collection of zero or more data elements. Elements of a List may be of mixed types.</p>
<p>Producers <b>must</b> represent List elements using a data structure which unambiguously indicates that multiple values are possible, such as a reference to a Perl array (an &quot;arrayref&quot;).</p>
<p>Consumers expecting a List <b>must</b> consider a String as equivalent to a List of length 1.</p> <h3>Map</h3>
<p>A <i>Map</i> is an unordered collection of zero or more data elements (&quot;values&quot;), indexed by associated String elements (&quot;keys&quot;). The Map's value elements may be of mixed types.</p> <h3>License String</h3>
<p>A <i>License String</i> is a subtype of String with a restricted set of values. Valid values are described in detail in the description of the &quot;license&quot; field.</p> <h3>URL</h3>
<p><i>URL</i> is a subtype of String containing a Uniform Resource Locator or Identifier. [ This type is called URL and not URI for historical reasons. ]</p> <h3>Version</h3>
<p>A <i>Version</i> is a subtype of String containing a value that describes the version number of packages or distributions. Restrictions on format are described in detail in the &quot;Version Formats&quot; section.</p> <h3>Version Range</h3>
<p>The <i>Version Range</i> type is a subtype of String. It describes a range of Versions that may be present or installed to fulfill prerequisites. It is specified in detail in the &quot;Version Ranges&quot; section.</p> <h2>STRUCTURE</h2>
<p>The metadata structure is a data element of type Map. This section describes valid keys within the Map.</p>
<p>Any keys not described in this specification document (whether top-level or within compound data structures described herein) are considered <i>custom keys</i> and <b>must</b> begin with an &quot;x&quot; or &quot;X&quot; and be followed by an underscore; i.e. they must match the pattern: &quot;qr{\Ax_}i&quot;. If a custom key refers to a compound data structure, subkeys within it do not need an &quot;x_&quot; or &quot;X_&quot; prefix.</p>
<p>Consumers of metadata may ignore any or all custom keys. All other keys not described herein are invalid and should be ignored by consumers. Producers must not generate or output invalid keys.</p>
<p>For each key, an example is provided followed by a description. The description begins with the version of spec in which the key was added or in which the definition was modified, whether the key is <i>required</i> or <i>optional</i> and the data type of the corresponding data element. These items are in parentheses, brackets and braces, respectively.</p>
<p>If a data type is a Map or Map subtype, valid subkeys will be described as well.</p>
<p>Some fields are marked <i>Deprecated</i>. These are shown for historical context and must not be produced in or consumed from any metadata structure of version 2 or higher.</p> <h3>REQUIRED FIELDS</h3>
<p><i>abstract</i></p>
<p>Example:</p>

<pre>  abstract =&gt; 'Build and install Perl modules'
</pre>
<p>(Spec 1.2) [required] {String}</p>
<p>This is a short description of the purpose of the distribution.</p>
<p><i>author</i></p>
<p>Example:</p>

<pre>  author =&gt; [ 'Ken Williams &lt;kwilliams@cpan.org&gt;' ]
</pre>
<p>(Spec 1.2) [required] {List of one or more Strings}</p>
<p>This List indicates the person(s) to contact concerning the distribution. The preferred form of the contact string is:</p>

<pre>  contact-name &lt;email-address&gt;
</pre>
<p>This field provides a general contact list independent of other structured fields provided within the &quot;resources&quot; field, such as &quot;bugtracker&quot;. The addressee(s) can be contacted for any purpose including but not limited to (security) problems with the distribution, questions about the distribution or bugs in the distribution.</p>
<p>A distribution's original author is usually the contact listed within this field. Co-maintainers, successor maintainers or mailing lists devoted to the distribution may also be listed in addition to or instead of the original author.</p>
<p><i>dynamic_config</i></p>
<p>Example:</p>

<pre>  dynamic_config =&gt; 1
</pre>
<p>(Spec 2) [required] {Boolean}</p>
<p>A boolean flag indicating whether a <i>Build.PL</i> or <i>Makefile.PL</i> (or similar) must be executed to determine prerequisites.</p>
<p>This field should be set to a true value if the distribution performs some dynamic configuration (asking questions, sensing the environment, etc.) as part of its configuration. This field should be set to a false value to indicate that prerequisites included in metadata may be considered final and valid for static analysis.</p>
<p>Note: when this field is true, post-configuration prerequisites are not guaranteed to bear any relation whatsoever to those stated in the metadata, and relying on them doing so is an error. See also &quot;Prerequisites for dynamically configured distributions&quot; in the implementors' notes.</p>
<p>This field explicitly <b>does not</b> indicate whether installation may be safely performed without using a Makefile or Build file, as there may be special files to install or custom installation targets (e.g. for dual-life modules that exist on CPAN as well as in the Perl core). This field only defines whether or not prerequisites are exactly as given in the metadata.</p>
<p><i>generated_by</i></p>
<p>Example:</p>

<pre>  generated_by =&gt; 'Module::Build version 0.36'
</pre>
<p>(Spec 1.0) [required] {String}</p>
<p>This field indicates the tool that was used to create this metadata. There are no defined semantics for this field, but it is traditional to use a string in the form &quot;Generating::Package version 1.23&quot; or the author's name, if the file was generated by hand.</p>
<p><i>license</i></p>
<p>Example:</p>

<pre>  license =&gt; [ 'perl_5' ]
  license =&gt; [ 'apache_2_0', 'mozilla_1_0' ]
</pre>
<p>(Spec 2) [required] {List of one or more License Strings}</p>
<p>One or more licenses that apply to some or all of the files in the distribution. If multiple licenses are listed, the distribution documentation should be consulted to clarify the interpretation of multiple licenses.</p>
<p>The following list of license strings are valid:</p>

<pre> string          description
 -------------   -----------------------------------------------
 agpl_3          GNU Affero General Public License, Version 3
 apache_1_1      Apache Software License, Version 1.1
 apache_2_0      Apache License, Version 2.0
 artistic_1      Artistic License, (Version 1)
 artistic_2      Artistic License, Version 2.0
 bsd             BSD License (three-clause)
 freebsd         FreeBSD License (two-clause)
 gfdl_1_2        GNU Free Documentation License, Version 1.2
 gfdl_1_3        GNU Free Documentation License, Version 1.3
 gpl_1           GNU General Public License, Version 1
 gpl_2           GNU General Public License, Version 2
 gpl_3           GNU General Public License, Version 3
 lgpl_2_1        GNU Lesser General Public License, Version 2.1
 lgpl_3_0        GNU Lesser General Public License, Version 3.0
 mit             MIT (aka X11) License
 mozilla_1_0     Mozilla Public License, Version 1.0
 mozilla_1_1     Mozilla Public License, Version 1.1
 openssl         OpenSSL License
 perl_5          The Perl 5 License (Artistic 1 &amp; GPL 1 or later)
 qpl_1_0         Q Public License, Version 1.0
 ssleay          Original SSLeay License
 sun             Sun Internet Standards Source License (SISSL)
 zlib            zlib License
</pre>
<p>The following license strings are also valid and indicate other licensing not described above:</p>

<pre> string          description
 -------------   -----------------------------------------------
 open_source     Other Open Source Initiative (OSI) approved license
 restricted      Requires special permission from copyright holder
 unrestricted    Not an OSI approved license, but not restricted
 unknown         License not provided in metadata
</pre>
<p>All other strings are invalid in the license field.</p>
<p><i>meta-spec</i></p>
<p>Example:</p>

<pre>  'meta-spec' =&gt; {
    version =&gt; '2',
    url     =&gt; 'http://search.cpan.org/perldoc?CPAN::Meta::Spec',
  }
</pre>
<p>(Spec 1.2) [required] {Map}</p>
<p>This field indicates the version of the CPAN Meta Spec that should be used to interpret the metadata. Consumers must check this key as soon as possible and abort further metadata processing if the meta-spec version is not supported by the consumer.</p>
<p>The following keys are valid, but only &quot;version&quot; is required.</p>
<dl> 
<dt>version</dt> 
<dd>This subkey gives the integer <i>Version</i> of the CPAN Meta Spec against which the document was generated.</dd> 
<dt>url</dt> 
<dd>This is a <i>URL</i> of the metadata specification document corresponding to the given version. This is strictly for human-consumption and should not impact the interpretation of the document. <p>For the version 2 spec, either of these are recommended:</p> </dd>
</dl> <ul> <li>&quot;https://metacpan.org/pod/CPAN::Meta::Spec&quot;</li> <li>&quot;http://search.cpan.org/perldoc?CPAN::Meta::Spec&quot;</li>
</ul> 
<p><i>name</i></p>
<p>Example:</p>

<pre>  name =&gt; 'Module-Build'
</pre>
<p>(Spec 1.0) [required] {String}</p>
<p>This field is the name of the distribution. This is often created by taking the &quot;main package&quot; in the distribution and changing &quot;::&quot; to &quot;-&quot;, but the name may be completely unrelated to the packages within the distribution. For example, LWP::UserAgent is distributed as part of the distribution name &quot;libwww-perl&quot;.</p>
<p><i>release_status</i></p>
<p>Example:</p>

<pre>  release_status =&gt; 'stable'
</pre>
<p>(Spec 2) [required] {String}</p>
<p>This field provides the release status of this distribution. If the &quot;version&quot; field contains an underscore character, then &quot;release_status&quot; <b>must not</b> be &quot;stable.&quot;</p>
<p>The &quot;release_status&quot; field <b>must</b> have one of the following values:</p>
<dl> 
<dt>stable</dt> 
<dd>This indicates an ordinary, &quot;final&quot; release that should be indexed by PAUSE or other indexers.</dd> 
<dt>testing</dt> 
<dd>This indicates a &quot;beta&quot; release that is substantially complete, but has an elevated risk of bugs and requires additional testing. The distribution should not be installed over a stable release without an explicit request or other confirmation from a user. This release status may also be used for &quot;release candidate&quot; versions of a distribution.</dd> 
<dt>unstable</dt> 
<dd>This indicates an &quot;alpha&quot; release that is under active development, but has been released for early feedback or testing and may be missing features or may have serious bugs. The distribution should not be installed over a stable release without an explicit request or other confirmation from a user.</dd>
</dl>
<p>Consumers <b>may</b> use this field to determine how to index the distribution for CPAN or other repositories in addition to or in replacement of heuristics based on version number or file name.</p>
<p><i>version</i></p>
<p>Example:</p>

<pre>  version =&gt; '0.36'
</pre>
<p>(Spec 1.0) [required] {Version}</p>
<p>This field gives the version of the distribution to which the metadata structure refers.</p> <h3>OPTIONAL FIELDS</h3>
<p><i>description</i></p>
<p>Example:</p>

<pre>    description =&gt;  &quot;Module::Build is a system for &quot;
      . &quot;building, testing, and installing Perl modules. &quot;
      . &quot;It is meant to ... blah blah blah ...&quot;,
</pre>
<p>(Spec 2) [optional] {String}</p>
<p>A longer, more complete description of the purpose or intended use of the distribution than the one provided by the &quot;abstract&quot; key.</p>
<p><i>keywords</i></p>
<p>Example:</p>

<pre>  keywords =&gt; [ qw/ toolchain cpan dual-life / ]
</pre>
<p>(Spec 1.1) [optional] {List of zero or more Strings}</p>
<p>A List of keywords that describe this distribution. Keywords <b>must not</b> include whitespace.</p>
<p><i>no_index</i></p>
<p>Example:</p>

<pre>  no_index =&gt; {
    file      =&gt; [ 'My/Module.pm' ],
    directory =&gt; [ 'My/Private' ],
    package   =&gt; [ 'My::Module::Secret' ],
    namespace =&gt; [ 'My::Module::Sample' ],
  }
</pre>
<p>(Spec 1.2) [optional] {Map}</p>
<p>This Map describes any files, directories, packages, and namespaces that are private to the packaging or implementation of the distribution and should be ignored by indexing or search tools. Note that this is a list of exclusions, and the spec does not define what to <i>include</i> - see &quot;Indexing distributions a la PAUSE&quot; in the implementors notes for more information.</p>
<p>Valid subkeys are as follows:</p>
<dl> 
<dt>file</dt> 
<dd>A <i>List</i> of relative paths to files. Paths <b>must be</b> specified with unix conventions.</dd> 
<dt>directory</dt> 
<dd>A <i>List</i> of relative paths to directories. Paths <b>must be</b> specified with unix conventions. <p>[ Note: previous editions of the spec had &quot;dir&quot; instead of &quot;directory&quot; ]</p> </dd> 
<dt>package</dt> 
<dd>A <i>List</i> of package names.</dd> 
<dt>namespace</dt> 
<dd>A <i>List</i> of package namespaces, where anything below the namespace must be ignored, but <i>not</i> the namespace itself. <p>In the example above for &quot;no_index&quot;, &quot;My::Module::Sample::Foo&quot; would be ignored, but &quot;My::Module::Sample&quot; would not.</p> </dd>
</dl>
<p><i>optional_features</i></p>
<p>Example:</p>

<pre>  optional_features =&gt; {
    sqlite =&gt; {
      description =&gt; 'Provides SQLite support',
      prereqs =&gt; {
        runtime =&gt; {
          requires =&gt; {
            'DBD::SQLite' =&gt; '1.25'
          }
        }
      }
    }
  }
</pre>
<p>(Spec 2) [optional] {Map}</p>
<p>This Map describes optional features with incremental prerequisites. Each key of the &quot;optional_features&quot; Map is a String used to identify the feature and each value is a Map with additional information about the feature. Valid subkeys include:</p>
<dl> 
<dt>description</dt> 
<dd>This is a String describing the feature. Every optional feature should provide a description</dd> 
<dt>prereqs</dt> 
<dd>This entry is required and has the same structure as that of the &quot;prereqs&quot; key. It provides a list of package requirements that must be satisfied for the feature to be supported or enabled. <p>There is one crucial restriction: the prereqs of an optional feature <b>must not</b> include &quot;configure&quot; phase prereqs.</p> </dd>
</dl>
<p>Consumers <b>must not</b> include optional features as prerequisites without explicit instruction from users (whether via interactive prompting, a function parameter or a configuration value, etc. ).</p>
<p>If an optional feature is used by a consumer to add additional prerequisites, the consumer should merge the optional feature prerequisites into those given by the &quot;prereqs&quot; key using the same semantics. See &quot;Merging and Resolving Prerequisites&quot; for details on merging prerequisites.</p>
<p><i>Suggestion for disuse:</i> Because there is currently no way for a distribution to specify a dependency on an optional feature of another dependency, the use of &quot;optional_feature&quot; is discouraged. Instead, create a separate, installable distribution that ensures the desired feature is available. For example, if &quot;Foo::Bar&quot; has a &quot;Baz&quot; feature, release a separate &quot;Foo-Bar-Baz&quot; distribution that satisfies requirements for the feature.</p>
<p><i>prereqs</i></p>
<p>Example:</p>

<pre>  prereqs =&gt; {
    runtime =&gt; {
      requires =&gt; {
        'perl'          =&gt; '5.006',
        'File::Spec'    =&gt; '0.86',
        'JSON'          =&gt; '2.16',
      },
      recommends =&gt; {
        'JSON::XS'      =&gt; '2.26',
      },
      suggests =&gt; {
        'Archive::Tar'  =&gt; '0',
      },
    },
    build =&gt; {
      requires =&gt; {
        'Alien::SDL'    =&gt; '1.00',
      },
    },
    test =&gt; {
      recommends =&gt; {
        'Test::Deep'    =&gt; '0.10',
      },
    }
  }
</pre>
<p>(Spec 2) [optional] {Map}</p>
<p>This is a Map that describes all the prerequisites of the distribution. The keys are phases of activity, such as &quot;configure&quot;, &quot;build&quot;, &quot;test&quot; or &quot;runtime&quot;. Values are Maps in which the keys name the type of prerequisite relationship such as &quot;requires&quot;, &quot;recommends&quot;, or &quot;suggests&quot; and the value provides a set of prerequisite relations. The set of relations <b>must</b> be specified as a Map of package names to version ranges.</p>
<p>The full definition for this field is given in the &quot;Prereq Spec&quot; section.</p>
<p><i>provides</i></p>
<p>Example:</p>

<pre>  provides =&gt; {
    'Foo::Bar' =&gt; {
      file    =&gt; 'lib/Foo/Bar.pm',
      version =&gt; '0.27_02',
    },
    'Foo::Bar::Blah' =&gt; {
      file    =&gt; 'lib/Foo/Bar/Blah.pm',
    },
    'Foo::Bar::Baz' =&gt; {
      file    =&gt; 'lib/Foo/Bar/Baz.pm',
      version =&gt; '0.3',
    },
  }
</pre>
<p>(Spec 1.2) [optional] {Map}</p>
<p>This describes all packages provided by this distribution. This information is used by distribution and automation mechanisms like PAUSE, CPAN, metacpan.org and search.cpan.org to build indexes saying in which distribution various packages can be found.</p>
<p>The keys of &quot;provides&quot; are package names that can be found within the distribution. If a package name key is provided, it must have a Map with the following valid subkeys:</p>
<dl> 
<dt>file</dt> 
<dd>This field is required. It must contain a Unix-style relative file path from the root of the distribution directory to a file that contains or generates the package. It may be given as &quot;META.yml&quot; or &quot;META.json&quot; to claim a package for indexing without needing a &quot;*.pm&quot;.</dd> 
<dt>version</dt> 
<dd>If it exists, this field must contains a <i>Version</i> String for the package. If the package does not have a $VERSION, this field must be omitted.</dd>
</dl>
<p><i>resources</i></p>
<p>Example:</p>

<pre>  resources =&gt; {
    license     =&gt; [ 'http://dev.perl.org/licenses/' ],
    homepage    =&gt; 'http://sourceforge.net/projects/module-build',
    bugtracker  =&gt; {
      web    =&gt; 'http://rt.cpan.org/Public/Dist/Display.html?Name=CPAN-Meta',
      mailto =&gt; 'meta-bugs@example.com',
    },
    repository  =&gt; {
      url  =&gt; 'git://github.com/dagolden/cpan-meta.git',
      web  =&gt; 'http://github.com/dagolden/cpan-meta',
      type =&gt; 'git',
    },
    x_twitter   =&gt; 'http://twitter.com/cpan_linked/',
  }
</pre>
<p>(Spec 2) [optional] {Map}</p>
<p>This field describes resources related to this distribution.</p>
<p>Valid subkeys include:</p>
<dl> 
<dt>homepage</dt> 
<dd>The official home of this project on the web.</dd> 
<dt>license</dt> 
<dd>A List of <i>URL</i>'s that relate to this distribution's license. As with the top-level &quot;license&quot; field, distribution documentation should be consulted to clarify the interpretation of multiple licenses provided here.</dd> 
<dt>bugtracker</dt> 
<dd>This entry describes the bug tracking system for this distribution. It is a Map with the following valid keys:  <pre>  web    - a URL pointing to a web front-end for the bug tracker
  mailto - an email address to which bugs can be sent
    </pre> </dd> 
<dt>repository</dt> 
<dd>This entry describes the source control repository for this distribution. It is a Map with the following valid keys:  <pre>  url  - a URL pointing to the repository itself
  web  - a URL pointing to a web front-end for the repository
  type - a lowercase string indicating the VCS used
    </pre> <p>Because a url like &quot;http://myrepo.example.com/&quot; is ambiguous as to type, producers should provide a &quot;type&quot; whenever a &quot;url&quot; key is given. The &quot;type&quot; field should be the name of the most common program used to work with the repository, e.g. &quot;git&quot;, &quot;svn&quot;, &quot;cvs&quot;, &quot;darcs&quot;, &quot;bzr&quot; or &quot;hg&quot;.</p> </dd>
</dl> <h3>DEPRECATED FIELDS</h3>
<p><i>build_requires</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>Replaced by &quot;prereqs&quot;</p>
<p><i>configure_requires</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>Replaced by &quot;prereqs&quot;</p>
<p><i>conflicts</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>Replaced by &quot;prereqs&quot;</p>
<p><i>distribution_type</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>This field indicated 'module' or 'script' but was considered meaningless, since many distributions are hybrids of several kinds of things.</p>
<p><i>license_uri</i></p>
<p><i>(Deprecated in Spec 1.2)</i> [optional] {URL}</p>
<p>Replaced by &quot;license&quot; in &quot;resources&quot;</p>
<p><i>private</i></p>
<p><i>(Deprecated in Spec 1.2)</i> [optional] {Map}</p>
<p>This field has been renamed to &quot;no_index&quot;.</p>
<p><i>recommends</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>Replaced by &quot;prereqs&quot;</p>
<p><i>requires</i></p>
<p><i>(Deprecated in Spec 2)</i> [optional] {String}</p>
<p>Replaced by &quot;prereqs&quot;</p> <h2>VERSION NUMBERS</h2> <h3>Version Formats</h3>
<p>This section defines the Version type, used by several fields in the CPAN Meta Spec.</p>
<p>Version numbers must be treated as strings, not numbers. For example, 1.200 <b>must not</b> be serialized as 1.2. Version comparison should be delegated to the Perl version module, version 0.80 or newer.</p>
<p>Unless otherwise specified, version numbers <b>must</b> appear in one of two formats:</p>
<dl> 
<dt>Decimal versions</dt> 
<dd>Decimal versions are regular &quot;decimal numbers&quot;, with some limitations. They <b>must</b> be non-negative and <b>must</b> begin and end with a digit. A single underscore <b>may</b> be included, but <b>must</b> be between two digits. They <b>must not</b> use exponential notation (&quot;1.23e-2&quot;).  <pre>   version =&gt; '1.234'       # OK
   version =&gt; '1.23_04'     # OK
   version =&gt; '1.23_04_05'  # Illegal
   version =&gt; '1.'          # Illegal
   version =&gt; '.1'          # Illegal
    </pre> </dd> 
<dt>Dotted-integer versions</dt> 
<dd>Dotted-integer (also known as dotted-decimal) versions consist of positive integers separated by full stop characters (i.e. &quot;dots&quot;, &quot;periods&quot; or &quot;decimal points&quot;). This are equivalent in format to Perl &quot;v-strings&quot;, with some additional restrictions on form. They must be given in &quot;normal&quot; form, which has a leading &quot;v&quot; character and at least three integer components. To retain a one-to-one mapping with decimal versions, all components after the first <b>should</b> be restricted to the range 0 to 999. The final component <b>may</b> be separated by an underscore character instead of a period.  <pre>   version =&gt; 'v1.2.3'      # OK
   version =&gt; 'v1.2_3'      # OK
   version =&gt; 'v1.2.3.4'    # OK
   version =&gt; 'v1.2.3_4'    # OK
   version =&gt; 'v2009.10.31' # OK
   version =&gt; 'v1.2'          # Illegal
   version =&gt; '1.2.3'         # Illegal
   version =&gt; 'v1.2_3_4'      # Illegal
   version =&gt; 'v1.2009.10.31' # Not recommended
    </pre> </dd>
</dl> <h3>Version Ranges</h3>
<p>Some fields (prereq, optional_features) indicate the particular version(s) of some other module that may be required as a prerequisite. This section details the Version Range type used to provide this information.</p>
<p>The simplest format for a Version Range is just the version number itself, e.g. 2.4. This means that <b>at least</b> version 2.4 must be present. To indicate that <b>any</b> version of a prerequisite is okay, even if the prerequisite doesn't define a version at all, use the version 0.</p>
<p>Alternatively, a version range <b>may</b> use the operators &lt; (less than), &lt;= (less than or equal), &gt; (greater than), &gt;= (greater than or equal), == (equal), and != (not equal). For example, the specification &quot;&lt; 2.0&quot; means that any version of the prerequisite less than 2.0 is suitable.</p>
<p>For more complicated situations, version specifications <b>may</b> be AND-ed together using commas. The specification &gt;= 1.2, != 1.5, &lt; 2.0 indicates a version that must be <b>at least</b> 1.2, <b>less than</b> 2.0, and <b>not equal to</b> 1.5.</p> <h2>PREREQUISITES</h2> <h3>Prereq Spec</h3>
<p>The &quot;prereqs&quot; key in the top-level metadata and within &quot;optional_features&quot; define the relationship between a distribution and other packages. The prereq spec structure is a hierarchical data structure which divides prerequisites into <i>Phases</i> of activity in the installation process and <i>Relationships</i> that indicate how prerequisites should be resolved.</p>
<p>For example, to specify that &quot;Data::Dumper&quot; is &quot;required&quot; during the &quot;test&quot; phase, this entry would appear in the distribution metadata:</p>

<pre>  prereqs =&gt; {
    test =&gt; {
      requires =&gt; {
        'Data::Dumper' =&gt; '2.00'
      }
    }
  }
</pre>
<p><i>Phases</i></p>
<p>Requirements for regular use must be listed in the &quot;runtime&quot; phase. Other requirements should be listed in the earliest stage in which they are required and consumers must accumulate and satisfy requirements across phases before executing the activity. For example, &quot;build&quot; requirements must also be available during the &quot;test&quot; phase.</p>

<pre>  before action       requirements that must be met
  ----------------    --------------------------------
  perl Build.PL       configure
  perl Makefile.PL
  make                configure, runtime, build
  Build
  make test           configure, runtime, build, test
  Build test
</pre>
<p>Consumers that install the distribution must ensure that <i>runtime</i> requirements are also installed and may install dependencies from other phases.</p>

<pre>  after action        requirements that must be met
  ----------------    --------------------------------
  make install        runtime
  Build install
</pre>
<dl> 
<dt>configure</dt> 
<dd>The configure phase occurs before any dynamic configuration has been attempted. Libraries required by the configure phase <b>must</b> be available for use before the distribution building tool has been executed.</dd> 
<dt>build</dt> 
<dd>The build phase is when the distribution's source code is compiled (if necessary) and otherwise made ready for installation.</dd> 
<dt>test</dt> 
<dd>The test phase is when the distribution's automated test suite is run. Any library that is needed only for testing and not for subsequent use should be listed here.</dd> 
<dt>runtime</dt> 
<dd>The runtime phase refers not only to when the distribution's contents are installed, but also to its continued use. Any library that is a prerequisite for regular use of this distribution should be indicated here.</dd> 
<dt>develop</dt> 
<dd>The develop phase's prereqs are libraries needed to work on the distribution's source code as its author does. These tools might be needed to build a release tarball, to run author-only tests, or to perform other tasks related to developing new versions of the distribution.</dd>
</dl>
<p><i>Relationships</i></p>
<dl> 
<dt>requires</dt> 
<dd>These dependencies <b>must</b> be installed for proper completion of the phase.</dd> 
<dt>recommends</dt> 
<dd>Recommended dependencies are <i>strongly</i> encouraged and should be satisfied except in resource constrained environments.</dd> 
<dt>suggests</dt> 
<dd>These dependencies are optional, but are suggested for enhanced operation of the described distribution.</dd> 
<dt>conflicts</dt> 
<dd>These libraries cannot be installed when the phase is in operation. This is a very rare situation, and the &quot;conflicts&quot; relationship should be used with great caution, or not at all.</dd>
</dl> <h3>Merging and Resolving Prerequisites</h3>
<p>Whenever metadata consumers merge prerequisites, either from different phases or from &quot;optional_features&quot;, they should merged in a way which preserves the intended semantics of the prerequisite structure. Generally, this means concatenating the version specifications using commas, as described in the &quot;Version Ranges&quot; section.</p>
<p>Another subtle error that can occur in resolving prerequisites comes from the way that modules in prerequisites are indexed to distribution files on CPAN. When a module is deleted from a distribution, prerequisites calling for that module could indicate an older distribution should be installed, potentially overwriting files from a newer distribution.</p>
<p>For example, as of Oct 31, 2009, the CPAN index file contained these module-distribution mappings:</p>

<pre>  Class::MOP                   0.94  D/DR/DROLSKY/Class-MOP-0.94.tar.gz
  Class::MOP::Class            0.94  D/DR/DROLSKY/Class-MOP-0.94.tar.gz
  Class::MOP::Class::Immutable 0.04  S/ST/STEVAN/Class-MOP-0.36.tar.gz
</pre>
<p>Consider the case where &quot;Class::MOP&quot; 0.94 is installed. If a distribution specified &quot;Class::MOP::Class::Immutable&quot; as a prerequisite, it could result in Class-MOP-0.36.tar.gz being installed, overwriting any files from Class-MOP-0.94.tar.gz.</p>
<p>Consumers of metadata <b>should</b> test whether prerequisites would result in installed module files being &quot;downgraded&quot; to an older version and <b>may</b> warn users or ignore the prerequisite that would cause such a result.</p> <h2>SERIALIZATION</h2>
<p>Distribution metadata should be serialized (as a hashref) as JSON-encoded data and packaged with distributions as the file <i>META.json</i>.</p>
<p>In the past, the distribution metadata structure had been packed with distributions as <i>META.yml</i>, a file in the YAML Tiny format (for which, see YAML::Tiny). Tools that consume distribution metadata from disk should be capable of loading <i>META.yml</i>, but should prefer <i>META.json</i> if both are found.</p> <h2>NOTES FOR IMPLEMENTORS</h2> <h3>Extracting Version Numbers from Perl Modules</h3>
<p>To get the version number from a Perl module, consumers should use the &quot;MM-&gt;parse_version($file)&quot; method provided by ExtUtils::MakeMaker or Module::Metadata. For example, for the module given by $mod, the version may be retrieved in one of the following ways:</p>

<pre>  # via ExtUtils::MakeMaker
  my $file = MM-&gt;_installed_file_for_module($mod);
  my $version = MM-&gt;parse_version($file)
</pre>
<p>The private &quot;_installed_file_for_module&quot; method may be replaced with other methods for locating a module in @INC.</p>

<pre>  # via Module::Metadata
  my $info = Module::Metadata-&gt;new_from_module($mod);
  my $version = $info-&gt;version;
</pre>
<p>If only a filename is available, the following approach may be used:</p>

<pre>  # via Module::Build
  my $info = Module::Metadata-&gt;new_from_file($file);
  my $version = $info-&gt;version;
</pre> <h3>Comparing Version Numbers</h3>
<p>The version module provides the most reliable way to compare version numbers in all the various ways they might be provided or might exist within modules. Given two strings containing version numbers, $v1 and $v2, they should be converted to &quot;version&quot; objects before using ordinary comparison operators. For example:</p>

<pre>  use version;
  if ( version-&gt;new($v1) &lt;=&gt; version-&gt;new($v2) ) {
    print &quot;Versions are not equal\n&quot;;
  }
</pre>
<p>If the only comparison needed is whether an installed module is of a sufficiently high version, a direct test may be done using the string form of &quot;eval&quot; and the &quot;use&quot; function. For example, for module $mod and version prerequisite $prereq:</p>

<pre>  if ( eval &quot;use $mod $prereq (); 1&quot; ) {
    print &quot;Module $mod version is OK.\n&quot;;
  }
</pre>
<p>If the values of $mod and $prereq have not been scrubbed, however, this presents security implications.</p> <h3>Prerequisites for dynamically configured distributions</h3>
<p>When &quot;dynamic_config&quot; is true, it is an error to presume that the prerequisites given in distribution metadata will have any relationship whatsoever to the actual prerequisites of the distribution.</p>
<p>In practice, however, one can generally expect such prerequisites to be one of two things:</p>
<ul> <li>The minimum prerequisites for the distribution, to which dynamic configuration will only add items</li> <li>Whatever the distribution configured with on the releaser's machine at release time</li>
</ul>
<p>The second case often turns out to have identical results to the first case, albeit only by accident.</p>
<p>As such, consumers may use this data for informational analysis, but presenting it to the user as canonical or relying on it as such is invariably the height of folly.</p> <h3>Indexing distributions a la PAUSE</h3>
<p>While no_index tells you what must be ignored when indexing, this spec holds no opinion on how you should get your initial candidate list of things to possibly index. For &quot;normal&quot; distributions you might consider simply indexing the contents of lib/, but there are many fascinating oddities on CPAN and many dists from the days when it was normal to put the main .pm file in the root of the distribution archive - so PAUSE currently indexes all .pm and .PL files that are not either (a) specifically excluded by no_index (b) in &quot;inc&quot;, &quot;xt&quot;, or &quot;t&quot; directories, or common 'mistake' directories such as &quot;perl5&quot;.</p>
<p>Or: If you're trying to be PAUSE-like, make sure you skip &quot;inc&quot;, &quot;xt&quot; and &quot;t&quot; as well as anything marked as no_index.</p>
<p>Also remember: If the META file contains a provides field, you shouldn't be indexing anything in the first place - just use that.</p> <h2>SEE ALSO</h2>
<ul> <li>CPAN, &lt;http://www.cpan.org/&gt;</li> <li>JSON, &lt;http://json.org/&gt;</li> <li>YAML, &lt;http://www.yaml.org/&gt;</li> <li>CPAN</li> <li>CPANPLUS</li> <li>ExtUtils::MakeMaker</li> <li>Module::Build</li> <li>Module::Install</li> <li>CPAN::Meta::History::Meta_1_4</li>
</ul> <h2>HISTORY</h2>
<p>Ken Williams wrote the original CPAN Meta Spec (also known as the &quot;META.yml spec&quot;) in 2003 and maintained it through several revisions with input from various members of the community. In 2005, Randy Sims redrafted it from HTML to POD for the version 1.2 release. Ken continued to maintain the spec through version 1.4.</p>
<p>In late 2009, David Golden organized the version 2 proposal review process. David and Ricardo Signes drafted the final version 2 spec in April 2010 based on the version 1.4 spec and patches contributed during the proposal process.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
