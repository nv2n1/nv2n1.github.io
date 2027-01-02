---
title: "ExtUtils::ModuleMaker(3)"
name: "extutils-modulemaker"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker/"
description: "ExtUtils::ModuleMaker – Better than h2xs for creating modules"
---

<p>ExtUtils::ModuleMaker – Better than h2xs for creating modules</p> <h2>SYNOPSIS</h2>
<p>At the command prompt:</p><pre><code>    %   modulemaker</code></pre><p>Inside a Perl program:</p><pre><code>    use ExtUtils::ModuleMaker;
    $mod = ExtUtils::ModuleMaker-&gt;new(
        NAME =&gt; 'Sample::Module'
    );
    $mod-&gt;complete_build();
    $mod-&gt;dump_keys(qw|
        ...  # key provided as argument to constructor
        ...  # same
    |);
    $mod-&gt;dump_keys_except(qw|
        ...  # key provided as argument to constructor
        ...  # same
    |);
    $license = $mod-&gt;get_license();
    $mod-&gt;make_selections_defaults();</code></pre><h2>VERSION</h2>
<p>This document references version 0.63 of ExtUtils::ModuleMaker, released to CPAN on July 31 2018.</p> <h2>DESCRIPTION</h2>
<p>This module is a replacement for the most typical use of the <i>h2xs</i> utility bundled with all Perl distributions: the creation of the directories and files required for a pure-Perl module to be installable with <i>make</i> and distributable on the Comprehensive Perl Archive Network (CPAN).</p>
<p><i>h2xs</i> has many options which are useful -- indeed, necessary -- for the creation of a properly structured distribution that includes C code as well as Perl code. Most of the time, however, <i>h2xs</i> is used as follows</p>

<pre>    %   h2xs -AXn My::Module
</pre>
<p>to create a distribution containing only Perl code. ExtUtils::ModuleMaker is intended to be an easy-to-use replacement for <i>this</i> use of <i>h2xs</i>.</p>
<p>While you can call ExtUtils::ModuleMaker from within a Perl script (as in the SYNOPSIS above), it's easier to use with a command-prompt invocation of the <i>modulemaker</i> script bundled with this distribution:</p>

<pre>    %   modulemaker
</pre>
<p>Then respond to the prompts. For Perl programmers, laziness is a virtue -- and <i>modulemaker</i> is far and away the laziest way to create a pure Perl distribution which meets all the requirements for worldwide distribution via CPAN.</p> <h2>USAGE</h2> <h3>Usage from the command-line with <i>modulemaker</i></h3>
<p>The easiest way to use ExtUtils::ModuleMaker is to invoke the <i>modulemaker</i> script from the command-line. You can control the content of the files built by <i>modulemaker</i> either by supplying command-line options or -- easier still -- replying to the screen prompts in <i>modulemaker</i>'s interactive mode.</p>
<p><b>If you are encountering ExtUtils::ModuleMaker for the first time, you should</b> <b>turn now to the documentation for </b><b><i>modulemaker</i></b><b> which is bundled this</b> <b>distribution.</b> Return to this document once you have become familiar with <i>modulemaker</i>.</p> <h3>Use of Public Methods within a Perl Program</h3>
<p>You can use ExtUtils::ModuleMaker within a Perl script to generate the directories and files needed to begin work on a CPAN-ready Perl distribution. You will need to call &quot;new()&quot; and &quot;complete_build()&quot;, both of which are described in the next section. These two methods control the building of the file and directory structure for a new Perl distribution.</p>
<p>There are four other publicly available methods in this version of ExtUtils::ModuleMaker. &quot;dump_keys&quot;, &quot;dump_keys_except&quot; and &quot;get_license&quot; are intended primarily as shortcuts for trouble-shooting problems with an ExtUtils::ModuleMaker object. &quot;make_selections_defaults&quot; enables you to be even lazier in your use of ExtUtils::ModuleMaker by saving keystrokes entered for attributes.</p>
<p><i></i><i>&quot;new&quot;</i><i></i></p>
<p>Creates and returns an ExtUtils::ModuleMaker object. Takes a list containing key-value pairs with information specifying the structure and content of the new module(s). (In this documentation, we will sometimes refer to these key-value pairs as the <i>attributes</i> of the ExtUtils::ModuleMaker object.) With the exception of key &quot;EXTRA_MODULES&quot; (see below), the values in these pairs are all strings. Like most such lists of key-value pairs, this list is probably best held in a hash. Keys which may be specified are:</p>
<dl> 
<dt>•</dt> 
<dd>Required Argument</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>NAME <p>The <b>only</b> required feature. This is the name of the primary module (with '&quot;::&quot;' separators if needed). Will no longer support the older, Perl 4-style separator &quot;&quot;'&quot;&quot; like the module <i>D'Oh</i>. There is no current default for NAME; you must supply a name explicitly.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Other Important Arguments</dd>
</dl> <ul> <li>ABSTRACT <p>A short description of the module. CPAN likes to use this feature to describe the module. If the abstract contains an apostrophe (&quot;'&quot;), then the value corresponding to key &quot;ABSTRACT&quot; in the list passed to the constructor must be double-quoted; otherwise <i>Makefile.PL</i> gets messed up. Certain CPAN indexing features still work better if the abstract is 44 or fewer characters in length, but this does not appear to be as mandatory as in the past. (Defaults to dummy copy.)</p> </li> <li>VERSION <p>A string holding the version number. For alpha releases, include an underscore to the right of the dot like &quot;0.31_21&quot;. (Default is 0.01.)</p> </li> <li>LICENSE <p>Which license to include in the Copyright section. You can choose one of the standard licenses by including 'perl', 'gpl', 'artistic', and 18 others approved by opensource.org. The default is to choose the 'perl' flavor which is to share it &quot;under the same terms as Perl itself.&quot;</p> <p>Other licenses can be added by individual module authors to ExtUtils::ModuleMaker::Licenses::Local to keep your company lawyers happy.</p> <p>Some licenses include placeholders that will be replaced with AUTHOR information.</p> </li> <li>BUILD_SYSTEM <p>This can take one of three values:</p> </li>
</ul> <ul> <li>'ExtUtils::MakeMaker' <p>The first generates a basic Makefile.PL file for your module.</p> </li> <li>'Module::Build' <p>The second creates a Build.PL file.</p> </li> <li>'Module::Build and Proxy' <p>The third creates a Build.PL along with a proxy Makefile.PL script that attempts to install Module::Build if necessary, and then runs the Build.PL script. This option is recommended if you want to use Module::Build as your build system. See Module::Build::Compat for more details.</p> <p><b>Note:</b> To correct a discrepancy between the documentation and code in earlier versions of ExtUtils::ModuleMaker, we now explicitly provide this synonym for the third option:</p>  <pre>    'Module::Build and proxy Makefile.PL'
    </pre> <p>(Thanks to David A Golden for spotting this bug.)</p> </li>
</ul> 
<ul> <li>COMPACT <p>For a module named &quot;Foo::Bar::Baz&quot; creates a base directory named &quot;Foo-Bar-Baz&quot; instead of Foo/Bar/Baz. (Default is off.)</p> </li> <li>VERBOSE <p>Prints messages to STDOUT as it creates directories, writes files, etc. (Default is off.)</p> </li> <li>PERMISSIONS <p>Used to create new directories. (Default is 0755: group and world can not write.)</p> </li> <li>USAGE_MESSAGE <p>Message given when the module &quot;die&quot;s. Scripts should set this to the same string it would print if the user asked for help. (A reasonable default is provided.)</p> </li> <li>NEED_POD <p>Include POD section in <i>*.pm</i> files created. (Default is on.)</p> </li> <li>NEED_NEW_METHOD <p>Include a simple &quot;new()&quot; method in the <i>*.pm</i> files created. (Default is on.)</p> </li> <li>CHANGES_IN_POD <p>Omit a <i>Changes</i> file, but instead add a HISTORY section to the POD. (Default is off).</p> </li> <li>INCLUDE_MANIFEST_SKIP <p>Boolean value which, if true, includes a <i>MANIFEST.SKIP</i> file in the distribution with reasonable default values facilitating use of the <i>make</i> <i>manifest</i> command during module development. (Thanks to David A Golden for this feature. Default is off.)</p> </li> <li>INCLUDE_TODO <p>Boolean value which, if true, includes a <i>Todo</i> file in the distribution in which the module's author or maintainer can discuss future lines of development. (Default is on.)</p> </li> <li>INCLUDE_LICENSE <p>Boolean value which, if true, includes a <i>LICENSE</i> file in the distribution. (Which LICENSE file is determined in the LICENSE option.) (Default is on.)</p> </li> <li>INCLUDE_SCRIPTS_DIRECTORY <p>Boolean value which, if true, includes a <i>scripts/</i> directory (at the same level as <i>lib/</i> or <i>t/</i>). (Default is on.)</p> </li> <li>INCLUDE_WARNINGS <p>Boolean value which, if true, inserts &quot;use warnings;&quot; in all Perl modules created by use of this module. (Default is off.)</p> </li> <li>INCLUDE_ID_LINE <p>Boolean value which, if true, inserts &quot;#$Id$&quot; in all Perl modules created by use of this module for the purpose of inserting a Subversion file 'Id' string. (Default is off.)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Arguments Related to the Module's Author</dd>
</dl> <ul> <li>AUTHOR <p>Name of the author. If the author's name contains an apostrophe (&quot;'&quot;), then the corresponding value in the list passed to the constructor must be double-quoted; otherwise <i>Makefile.PL</i> gets messed up. (Defaults to dummy copy.)</p> </li> <li>EMAIL <p>Email address of the author. If the author's e-mail address contains an apostrophe (&quot;'&quot;), then the corresponding value in the list passed to the constructor must be double-quoted; otherwise <i>Makefile.PL</i> gets messed up. (Defaults to dummy copy.)</p> </li> <li>CPANID <p>The CPANID of the author. (Defaults to dummy copy. To suppress printing of this line entirely, set &quot;CPANID&quot; to a Perl-false value such as an empty string.)</p> </li> <li>WEBSITE <p>The personal or organizational website of the author. (Defaults to dummy copy. To suppress printing of this line entirely, set &quot;CPANID&quot; to a Perl-false value such as an empty string.)</p> </li> <li>ORGANIZATION <p>Company or group owning the module. (Defaults to dummy copy. To suppress printing of this line entirely, set &quot;CPANID&quot; to a Perl-false value such as an empty string.)</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Argument Related to Multiple Modules within a Distribution</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>EXTRA_MODULES <p>A reference to an array of hashes, each of which contains values for additional modules in the distribution.</p>  <pre>    $mod = ExtUtils::ModuleMaker-&gt;new(
        NAME           =&gt; 'Alpha::Beta',
        EXTRA_MODULES  =&gt; [
            { NAME =&gt; 'Alpha::Beta::Gamma' },
            { NAME =&gt; 'Alpha::Beta::Delta' },
            { NAME =&gt; 'Alpha::Beta::Gamma::Epsilon' },
        ],
    );
    </pre> <p>As with the primary module, the only attribute required for each extra module is &quot;NAME&quot;. Other attributes may be supplied but the primary module's values will be used if no value is given here.</p> <p>Each extra module will be created in the correct relative place in the <i>lib</i> directory. By default, a test file will also be created in the <i>t</i> directory corresponding to each extra module to test that it loads properly. (See EXTRA_MODULES_SINGLE_TEST_FILE below to learn how to change this behavior.) However, no other supporting documents (<i>e.g.,</i> README, Changes) will be created.</p> <p>This is one major improvement over the earlier <i>h2xs</i> as you can now build multi-module packages.</p> </dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Arguments Related to Test Files</dd>
</dl> <ul> <li>FIRST_TEST_NUMBER <p>A non-negative natural number from which the count begins in test files that are numerically ordered. (Default is 1.)</p> </li> <li>TEST_NUMBER_FORMAT <p>In test files that are numerically ordered, a Perl &quot;sprintf&quot; formatting string that specifies how FIRST_TEST_NUMBER is to be formatted. (Default is &quot;%03d&quot;.)</p> </li> <li>TEST_NAME <p>String forming the core of the name of a test file. (Default is &quot;load&quot;).</p> </li> <li>TEST_NAME_DERIVED_FROM_MODULE_NAME <p>Boolean value which, when true, tells ExtUtils::ModuleMaker to create a file in the test suite with a name derived from the <i>.pm</i> package it is testing, thereby overriding any value set in the TEST_NAME attribute. For example, for a module called 'Alpha::Sigma::Tau', a test file named <i>t/Alpha_Sigma_Tau.t</i> will be created. (Default is off.)</p> </li> <li>TEST_NAME_SEPARATOR <p>String holding the character which joins components of a test file's name, <i>e.g.,</i> the character used to join 001 and &lt;load&gt; in a file named <i>001_load.t</i>. (Defaults to an underscore &quot;_&quot;.)</p> </li> <li>EXTRA_MODULES_SINGLE_TEST_FILE <p>Boolean value which, when true and when extra modules have been specified in the EXTRA_MODULES attribute, will put tests for those extra modules in a single test file rather than in individual test files corresponding to each module. (Default is off.)</p> </li> <li>INCLUDE_POD_COVERAGE_TEST <p>Boolean value which, if true, causes a test file called <i>t/pod-coverage.t</i> to be included in the <i>t/</i> directory. This test is advocated by some Perl quality assurance experts and module authors. However, since the maintainer of ExtUtils::ModuleMaker is not persuaded of its worth, default is off.</p> </li> <li>INCLUDE_POD_TEST <p>Boolean value which, if true, causes a test file called <i>t/pod.t</i> to be included in the <i>t/</i> directory. This test is advocated by some Perl quality assurance experts and module authors. However, since the maintainer of ExtUtils::ModuleMaker is not persuaded of its worth, default is off.</p> </li> <li>INCLUDE_FILE_IN_PM <p>String holding a path to a file containing Perl code and/or documentation which will be included in each <i>lib/*.pm</i> file created in a particular distribution. By default, such content is placed after any constructor and before the main POD block. This could, for example, be used to insert stub subroutines in each package within a distribution. Default is off.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Arguments for Advanced Usages</dd>
</dl> <ul> <li>INTERACTIVE <p>Activates interactive mode in <i>modulemaker</i> utility. The interactive mode presents the user with a series of menus from which the user selects features by entering text at the command prompt. This attribute should only be used by interactive scripts like <i>modulemaker</i>. (Default is off.)</p> </li> <li>ALT_BUILD <p>Name of a Perl package holding methods which override those called withiin &quot;complete_build&quot; to shape the content of files created by using ExtUtils::ModuleMaker. See &quot;An Alternative Approach to Subclassing&quot; below.</p> </li>
</ul> 
<p><i></i><i>&quot;complete_build&quot;</i><i></i></p>
<p>Creates all directories and files as configured by the key-value pairs passed to &quot;ExtUtils::ModuleMaker::new&quot;. Returns a true value if all specified files are created -- but this says nothing about whether those files have been created with the correct content.</p>
<p><i></i><i>&quot;dump_keys&quot;</i><i></i></p>
<p>When troubleshooting problems with an ExtUtils::ModuleMaker object, it is often useful to use <i>Data::Dumper</i> to dump the contents of the object. Use &quot;dump_keys()&quot; when you only need to examine a few of the object's attributes.</p>

<pre>    $mod-&gt;dump_keys( qw| NAME ABSTRACT | );
</pre>
<p><i></i><i>&quot;dump_keys_except&quot;</i><i></i></p>
<p>When troubleshooting problems with an ExtUtils::ModuleMaker object, it is often useful to use <i>Data::Dumper</i> to dump the contents of the object. However, since certain elements of that object are often quite lengthy (<i>e.g,</i> the values of keys &quot;LicenseParts&quot; and &quot;USAGE_MESSAGE&quot;), it's handy to have a dumper function that dumps all keys <i>except</i> certain designated keys.</p>

<pre>    $mod-&gt;dump_keys_except(qw| LicenseParts USAGE_MESSAGE |);
</pre>
<p><i></i><i>&quot;get_license&quot;</i><i></i></p>
<p>Returns a string which nicely formats a short version of the License and Copyright information.</p>

<pre>    $license = $mod-&gt;get_license();
    print $license;
</pre>
<p>... will print something like this:</p>

<pre>    =====================================================================
    =====================================================================
    [License Information]
    =====================================================================
    =====================================================================
    [Copyright Information]
    =====================================================================
    =====================================================================
</pre>
<p>(Earlier versions of ExtUtils::ModuleMaker contained a &quot;Display_License&quot; function in each of submodules <i>ExtUtils::ModuleMaker::Licenses::Standard</i> and <i>ExtUtils::ModuleMaker::Licenses::Local</i>. These functions were never publicly documented or tested. &quot;get_license()&quot; is intended as a replacement for those two functions.)</p>
<p><i></i><i>&quot;make_selections_defaults()&quot;</i><i></i></p>
<p>Saves the values you entered as arguments passed to &quot;new()&quot; in a personal defaults file so that they supersede the defaults provided by ExtUtils::ModuleMaker itself.</p>
<p>This is an advanced usage of ExtUtils::ModuleMaker. If you have used ExtUtils::ModuleMaker more than once, you have probably typed in a choice for &quot;AUTHOR&quot;, &quot;EMAIL&quot;, etc., more than once. To save unnecessary typing and reduce typing errors, ExtUtils::ModuleMaker now offers you the possibility of establishing <b>personal default values</b> which override the default values supplied with the distribution and found in <i>lib/ExtUtils/ModuleMaker/Defaults.pm</i>.</p>
<p>Suppose that you have called &quot;ExtUtils::ModuleMaker::new()&quot; as follows:</p>

<pre>    $mod = ExtUtils::ModuleMaker-&gt;new(
        NAME            =&gt; 'Sample::Module',
        ABSTRACT        =&gt; 'Now is the time to join the party',
        AUTHOR          =&gt; 'Hilton Stallone',
        CPANID          =&gt; 'RAMBO',
        ORGANIZATION    =&gt; 'Parliamentary Pictures',
        WEBSITE         =&gt; 'http://parliamentarypictures.com',
        EMAIL           =&gt; 'hiltons@parliamentarypictures.com',
    );
</pre>
<p>While $mod is still in scope, you can call:</p>

<pre>    $mod-&gt;make_selections_defaults()
</pre>
<p>and the values selected -- <b>with two important exceptions</b> -- will be saved in a <i>Personal/Defaults.pm</i> file stored in your home directory. The next time you invoke ExtUtils::ModuleMaker, the new values will appear in the appropriate locations in the files created by &quot;complete_build()&quot;. They will also appear in the menus provided on screen by the <i>modulemaker</i> utility.</p>
<p>What are those two important exceptions?</p>
<ul> <li>&quot;NAME&quot; <p>You cannot enter a default value for &quot;NAME&quot;: the name of the module you are creating. ExtUtil::ModuleMaker's own defaults file omits a value for &quot;NAME&quot; to prevent you from overwriting an already existing module. (More precisely, the default value is an empty string. ExtUtil::ModuleMaker will throw an error if you attempt to create a module whose name is empty.) This precaution applies to your personal defaults file as well.</p> </li> <li>&quot;ABSTRACT&quot; <p>Since every module you create presumably has its own unique purpose, every module must have a unique &quot;ABSTRACT&quot; to summarize that purpose. ExtUtil::ModuleMaker supplies the following string as the default value for the &quot;ABSTRACT&quot; key:</p>  <pre>    Module abstract (&lt;= 44 characters) goes here
    </pre> <p>... a string which, not coincidentally, happens to be exactly 44 characters long -- so you can just overstrike it. This will be the default value for &quot;ABSTRACT&quot; in any <i>Personal/Defaults.pm</i> file you create as well.</p> </li>
</ul> <h2>CUSTOMIZATION</h2>
<p>ExtUtils::ModuleMaker is designed to be customizable to your needs and to offer you more flexibility as you become more experienced with it.</p> <h3>Via <i>modulemaker</i> Utility Interactive Mode</h3>
<p>As with everything else about ExtUtils::ModuleMaker, the easiest, laziest way to get started is via the <i>modulemaker</i> utility; see its documentation. Suppose that you have entered your correct name, email address and website at the prompts in <i>modulemaker</i>'s Author Menu.</p>

<pre>  ------------------------
  modulemaker: Author Menu
      Feature       Current Value
  N - Author        'John Q Public'
  C - CPAN ID       'MODAUTHOR'
  O - Organization  'XYZ Corp.'
  W - Website       'http://public.net/~jqpublic'
  E - Email         'jqpublic@public.net'
  R - Return to main menu
  X - Exit immediately
  Please choose which feature you would like to edit:
</pre>
<p>Why should you ever have to enter this information again? Return to the <i>modulemaker</i> Main Menu (&quot;R&quot;).</p>

<pre>  ------------------------
  modulemaker: Main Menu
      Feature                     Current Value
  N - Name of module              ''
  S - Abstract                    'Module abstract (&lt;= 44 characters) goes here'
  A - Author information
  L - License                     'perl'
  D - Directives
  B - Build system                'ExtUtils::MakeMaker'
  G - Generate module
  H - Generate module;
      save selections as defaults
  X - Exit immediately
  Please choose which feature you would like to edit:
</pre>
<p>Select &quot;H&quot; instead of &quot;G&quot; to generate the distribution. An internal call to &quot;make_selections_defaults()&quot; will save those selections in a personal defaults file and present them to you on the Author Menu the next time you go to use it.</p> <h3>Via <i>modulemaker</i> Utility Command-Line Options Mode</h3>
<p>For simplicity, not all of ExtUtils::ModuleMaker's default values are represented on <i>modulemaker</i>'s menus. Those that are not represented on those menus cannot be changed from there. They <i>can</i>, however, in many cases be specified as options passed to <i>modulemaker</i> on the command-line and automatically saved as personal defaults by including the &quot;s&quot; flag as one of those options. If, for example, your name is 'John Q Public' and you want all modules you create to have compact top-level directories, you would call:</p>

<pre>    %   modulemaker -Icsn Sample::Module -u 'John Q Public'
</pre>
<p>A distribution with a top-level directory <i>Sample-Module</i> would be created. 'John Q Public' would appear in appropriate places in <i>Sample-Module/Makefile.PL</i> and <i>Sample-Module/lib/Sample/Module.pm</i>. You could then throw away the entire <i>Sample-Module</i> directory tree. The <i>next</i> time you call &quot;modulemaker&quot;, the call</p>

<pre>    %   modulemaker -In Second::Module
</pre>
<p>would suffice to generate a compact top-level directory and 'John Q Public' would appear in appropriate locations instead of the dreaded 'A. U. Thor'.</p> <h3>Via &quot;ExtUtils::ModuleMaker::new()&quot;</h3>
<p>In <i>all</i> cases, ExtUtils::ModuleMaker's default values can be overridden with arguments passed to &quot;new()&quot; inside a Perl program. The overriding can then be made permanent by calling &quot;make_selections_defaults()&quot;.</p>
<p>Suppose, for example,</p>
<dl> 
<dt>1.</dt> 
<dd>that you want the files in your test suite to appear in a numerical order starting from 0 rather than ExtUtils::ModuleMaker's own default starting point of 1;</dd> 
<dt>2.</dt> 
<dd>that you want the number in the test file's name to be formatted as a two-digit string padded with zeroes rather than ExtUtils::ModuleMaker's own default format of a three-digit, zero-padded string;</dd> 
<dt>3.</dt> 
<dd>that you want the numerical part of the test filename to be joined to the lexical part with a dot (&quot;.&quot;) rather than ExtUtils::ModuleMaker's own default linkage character of an underscore (&quot;_&quot;); and</dd> 
<dt>4.</dt> 
<dd>that you want the lexical part of the test filename to reflect the module's name rather than ExtUtils::ModuleMaker's default of &quot;load&quot;.</dd>
</dl>
<p>Your Perl program would look like this:</p>

<pre>    #!/usr/local/bin/perl
    use strict;
    use warnings;
    use ExtUtils::ModuleMaker;
    my $mod = ExtUtils::ModuleMaker-&gt;new(
        NAME        =&gt; 'Sample::Module',
        AUTHOR      =&gt; 'John Q Public',
        COMPACT     =&gt; 1,
        FIRST_TEST_NUMBER    =&gt; 0,
        TEST_NUMBER_FORMAT   =&gt; &quot;%02d&quot;,
        TEST_NAME_SEPARATOR  =&gt; q{.},
        TEST_NAME_DERIVED_FROM_MODULE_NAME =&gt; 1,
    );
    $mod-&gt;make_selections_defaults();
</pre>
<p>A subsequent call to the <i>modulemaker</i> utility,</p>

<pre>    %    modulemaker -In Second::Balcony::Jump
</pre>
<p>would generate a directory tree with a compact top-level, 'John Q Public' in appropriate locations in <i>Second-Balcony-Jump/Makefile.PL</i> and <i>Second-Balcony-Jump/lib/Second/Balcony/Jump.pm</i> and a test file called <i>Second-Balcony-Jump/t/00.Second.Balcony.Jump.t</i>.</p> <h3>Via Subclassing ExtUtils::ModuleMaker</h3>
<p>If you're a power-user, once you start playing with ExtUtils::ModuleMaker, you won't be able to stop. You'll ask yourself, &quot;Self, if I can change the default values, why can't I change the 'boilerplate' copy that appears inside the files which ExtUtils::ModuleMaker creates?&quot;</p>
<p>Now, you can. You can hack on the methods which &quot;ExtUtils::ModuleMaker::new()&quot; and &quot;complete_build()&quot; call internally to customize their results to your heart's desire. The key: build an entirely new Perl extension whose <i>lib/*.pm</i> file has methods that override the methods you need overridden -- and <i>only</i> those methods. Follow these steps:</p>
<p><i>1. Study </i><i>ExtUtils::ModuleMaker::Defaults</i><i>, </i><i>::Initializers</i><i> and </i><i>::StandardText</i><i></i></p>
<p>ExtUtils::ModuleMaker's default values are stored in <i>lib/ExtUtils/ModuleMaker/Defaults.pm</i>, specifically, in its &quot;default_values()&quot; method. Identify those values which you wish to change.</p>
<p>ExtUtils::ModuleMaker's other internal methods are found in two other files: <i>/lib/ExtUtils/ModuleMaker/Initializers.pm</i> and <i>lib/ExtUtils/ModuleMaker/StandardText.pm</i>. Rule of thumb: If an internal method is called within &quot;new()&quot;, it is found in ExtUtils::ModuleMaker::Initializers. If it is called within &quot;complete_build()&quot;, it is found in ExtUtils::ModuleMaker::StandardText. Study these two packages to identify the methods you wish to override.</p>
<p><i>Hint:</i> If changing a default value in ExtUtils::ModuleMaker::Defaults will achieve your objective, make that change rather than trying to override methods in ExtUtils::ModuleMaker::Initializers or ExtUtils::ModuleMaker::StandardText.</p>
<p><i>Hint:</i> You should probably think about overriding methods in ExtUtils::ModuleMaker::StandardText before overriding those in ExtUtils::ModuleMaker::Initializers.</p>
<p><i>2. Use </i><i>modulemaker</i><i> to Create the Framework for a New Distribution</i></p>
<p>You're creating a new Perl extension. Who ya gonna call? <i>modulemaker</i>, natch! (If you have not read the documentation for <i>modulemaker</i> by this point, do so now.)</p>
<p>Suppose that you've gotten on the 'Perl Best Practices' bandwagon and want to create all your Perl extensions in the style recommended by Damian Conway in the book of the same name. Use <i>modulemaker</i> to create the framework:</p>

<pre>    %    modulemaker -Icqn ExtUtils::ModuleMaker::PBP \
         -u 'James E Keenan' \
         -p JKEENAN \
         -o 'Perl Seminar NY' \
         -w http://search.cpan.org/~jkeenan/
</pre>
<p>You used the &quot;-q&quot; option above because you do <i>not</i> want or need a constructor in the new package you are creating. That package will <i>inherit</i> its constructor from ExtUtils::ModuleMaker.</p>
<p><i>3. Edit the </i><i>lib/*.pm</i><i> File</i></p>
<p>Open up the best text-editor at your disposal and proceed to hack:</p>

<pre>    %    vi ExtUtils-ModuleMaker-PBP/lib/ExtUtils/ModuleMaker/PBP.pm
</pre>
<p>Add this line near the top of the file:</p>

<pre>    use base qw{ ExtUtils::ModuleMaker };
</pre>
<p>so that ExtUtils::ModuleMaker::PBP inherits from ExtUtils::ModuleMaker (which, in turn, inherits from ExtUtils::ModuleMaker::Defaults, ExtUtils::ModuleMaker::Initializers and ExtUtils::ModuleMaker::StandardText).</p>
<p>If you have carefully studied ExtUtils::ModuleMaker::Defaults, ExtUtils::ModuleMaker::StandardText and <i>Perl Best Practices</i>, you will write methods including the following:</p>

<pre>    sub default_values {
        my $self = shift;
        my $defaults_ref = $self-&gt;SUPER::default_values();
        $defaults_ref-&gt;{COMPACT}                        = 1;
        $defaults_ref-&gt;{FIRST_TEST_NUMBER}              = 0;
        $defaults_ref-&gt;{TEST_NUMBER_FORMAT}             = &quot;%02d&quot;;
        $defaults_ref-&gt;{EXTRA_MODULES_SINGLE_TEST_FILE} = 1;
        $defaults_ref-&gt;{TEST_NAME_SEPARATOR}            = q{.};
        $defaults_ref-&gt;{INCLUDE_TODO}                   = 0;
        $defaults_ref-&gt;{INCLUDE_POD_COVERAGE_TEST}      = 1;
        $defaults_ref-&gt;{INCLUDE_POD_TEST}               = 1;
        return $defaults_ref;;
    }
    sub text_Makefile {
        my $self = shift;
        my $Makefile_format = q~
    use strict;
    use warnings;
    use ExtUtils::MakeMaker;
    WriteMakefile(
        NAME            =&gt; '%s',
        AUTHOR          =&gt; '%s &lt;%s&gt;',
        VERSION_FROM    =&gt; '%s',
        ABSTRACT_FROM   =&gt; '%s',
        PL_FILES        =&gt; {},
        PREREQ_PM    =&gt; {
            'Test::More'    =&gt; 0,
            'version'       =&gt; 0,
        },
        dist            =&gt; { COMPRESS =&gt; 'gzip -9f', SUFFIX =&gt; 'gz', },
        clean           =&gt; { FILES =&gt; '%s-*' },
    );
    ~;
        my $text_of_Makefile = sprintf $Makefile_format,
            map { my $s = $_; $s =~ s{'}{\\'}g; $s; }
                $self-&gt;{NAME},
                $self-&gt;{AUTHOR},
                $self-&gt;{EMAIL},
                $self-&gt;{FILE},
                $self-&gt;{FILE},
                $self-&gt;{FILE};
        return $text_of_Makefile;
    }
</pre>
<p>Of course, for true Perl laziness, you'll use CPAN distribution ExtUtils::ModuleMaker::PBP, written by the author of ExtUtils::ModuleMaker as an exemplar of subclassing ExtUtils::ModuleMaker and generating the same output as Damian Conway's Module::Starter::PBP.</p>
<p><i>4. Test</i></p>
<p>How do you know you have correctly subclassed ExtUtils::ModuleMaker? With a test suite, of course. With careful editing, you can use many of ExtUtils::ModuleMaker's own tests in your new distribution. You will, of course, have to change a number of tests, because the default values implied by Conway's recommendations are different from ExtUtils::ModuleMaker's own defaults. Among other things, you will have to do a search-and-replace on all constructor calls.</p>

<pre>    %    perl -pi'*.bak' -e 's{ExtUtils::ModuleMaker-&gt;new}{ExtUtils::ModuleMaker::PBP-&gt;new}g;'
</pre>
<p>Of course, you <i>should</i> have written your tests first, right?</p>
<p><i>5. Install and Use</i></p>
<p>You would install your new distribution as you would any other Perl distribution, <i>i.e.,</i> with either ExtUtils::MakeMaker or Module::Build, depending on which you chose in creating your subclass.</p>

<pre>    #!/usr/local/bin/perl
    use strict;
    use warnings;
    use ExtUtils::ModuleMaker::PBP;
    my $mod = ExtUtils::ModuleMaker::PBP-&gt;new(
        NAME        =&gt; 'Sample::Module',
    );
    $mod-&gt;complete_build();
</pre>
<p>For an adaptation of the <i>modulemaker</i> utility to work with ExtUtils::ModuleMaker::PBP, see <i>mmkrpbp</i> which is bundled with the latter package.</p>
<p><i>An Alternative Approach to Subclassing</i></p>
<p>There is one other way to subclass to ExtUtils::ModuleMaker which bears mentioning, more because the author used it in the development of this version of ExtUtils::ModuleMaker than because it is recommended. If for some reason you do not wish to create a full-fledged Perl distribution for your subclass, you can simply write the subclassing package and store it in the same directory hierarchy on your system in which your personal defaults file is stored.</p>
<p>For example, suppose you are experimenting and only wish to override one method in ExtUtils::ModuleMaker::StandardText. You can create a package called ExtUtils::ModuleMaker::AlternativeText. If you are working on a Unix-like system, you would move that file such that its path would be:</p>

<pre>    &quot;$ENV{HOME}/.modulemaker/ExtUtils/ModuleMaker/AlternativeText.pm&quot;
</pre>
<p>You would then add one argument to your call to &quot;ExtUtils::ModuleMaker::new()&quot;:</p>

<pre>    my $mod = ExtUtils::ModuleMaker-&gt;new(
        NAME        =&gt; 'Sample::Module',
        ALT_BUILD   =&gt; 'ExtUtils::ModuleMaker::AlternativeText',
    );
</pre> <h2>CAVEATS</h2>
<ul> <li>Require Perl 5.6.1 <p>Support for versions of Perl earlier than 5.6.1 was dropped in version 0.57 released in May 2018.</p> </li> <li>Testing of <i>modulemaker</i>'s Interactive Mode <p>The easiest, laziest and recommended way of using this distribution is the command-line utility <i>modulemaker</i>, especially its interactive mode. However, this is necessarily the most difficult test, as its testing would require capturing the STDIN, STDOUT and STDERR for a process spawned by a &quot;system('modulemaker')&quot; call from within a test file. For now, the maintainer has relied on repeated visual inspection of the screen prompts generated by <i>modulemaker</i>. With luck, <i>Expect</i>-based tests will be available in a future version.</p> </li> <li>Testing <i>modulemaker</i> on Non-*nix-Like Operating Systems <p>Since testing the <i>modulemaker</i> utility from within the test suite requires a &quot;system()&quot; call, a clean test run depends in part on the way a given operating system parses command-line arguments. The maintainer has tested this on Darwin and Win32 and, thanks to a suggestion by A. Sinan Unur, solved a problem on Win32. Results on other operating systems may differ; feedback is welcome.</p> </li>
</ul> <h2>TO DO</h2>
<ul> <li>Tests for <i>modulemaker</i>'s interactive mode.</li> <li>Possible new &quot;USE_AS_BASE&quot; attribute which would insert modules from which user's new module will inherit.  <pre>    USE_AS_BASE =&gt; [ qw|
        Template::Toolkit
        Module::Build
        Lingua::Romana::Perligata
        Acme::Buffy
    | ],
    </pre> <p>Such an attribute would require replacement copy for &quot;ExtUtils::ModuleMaker::StandardText::block_begin()&quot;.</p> </li>
</ul> <h2>AUTHOR/MAINTAINER</h2>
<p>ExtUtils::ModuleMaker was originally written in 2001-02 by R. Geoffrey Avery (modulemaker [at] PlatypiVentures [dot] com). Since version 0.33 (July 2005) it has been maintained by James E. Keenan (jkeenan [at] cpan [dot] org).</p> <h2>SUPPORT</h2>
<p>Send email to jkeenan [at] cpan [dot] org. Please include 'modulemaker' in the subject line. Please report any bugs or feature requests to &quot;bug-ExtUtils-ModuleMaker@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p>
<p>Development repository: &lt;https://github.com/jkeenan/extutils-modulemaker&gt;</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks first and foremost to Geoff Avery for creating ExtUtils::ModuleMaker and popularizing it via presentations I attended at YAPC::NA::2003 (Boca Raton) and YAPC::EU::2003 (Paris).</p>
<p>Soon after I took over maintenance of ExtUtils::ModuleMaker, David A Golden became a driving force in its ongoing development, providing suggestions for additional functionality as well as bug reports. David is the author of ExtUtils::ModuleMaker::TT which, while not a pure subclass of ExtUtils::ModuleMaker, extends its functionality for users of Template::Toolkit.</p>
<p>Thanks for suggestions about testing the <i>modulemaker</i> utility to Michael G Schwern on perl.qa and A Sinan Unur and Paul Lalli on comp.lang.perl.misc. Thanks for help in dealing with a nasty bug in the testing to Perlmonks davidrw and tlm. That well known Perl hacker, Anonymous Guest, contributed another bug report on rt.cpan.org.</p>
<p>As development proceeded, several issues were clarified by members of Perlmonks.org. CountZero, xdg, Tanktalus, holli, TheDamian and nothingmuch made particularly useful suggestions, as did Brian Clarkson.</p>
<p>Thanks also go to the following beta testers: Alex Gill, Marc Prewitt, Scott Godin, Reinhard Urban and imacat.</p>
<p>Version 0.39 of ExtUtils::ModuleMaker encountered spurious testing failure reports from testers.cpan.org. These were eventually diagnosed as being due to bugs in the automated testing programs and/or their operating environments on different systems -- <i>i.e.,</i> to problems outside ExtUtils::ModuleMaker itself. Several Perlmonks helped investigate this problem: chromatic, dave_the_m, randyk, and njh.</p>
<p>Thanks to Paul M Sirianni for reporting bugs that led to versions 0.48 and 0.51.</p>
<p>Thanks to Chris Kirke for pointing to reports at http://cpants.cpanauthors.org/dist/ExtUtils-ModuleMaker of inconsistent $VERSION numbers across the component files.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 R. Geoffrey Avery. Revisions from v0.33 forward (c) 2005-2015 James E. Keenan. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p> <h2>SEE ALSO</h2>
<p><i>modulemaker</i>, <i>perlnewmod</i>, <i>h2xs</i>, <i>ExtUtils::MakeMaker</i>, <i>Module::Build</i>, <i>ExtUtils::ModuleMaker::PBP</i>, <i>ExtUtils::ModuleMaker::TT</i>, <i>mmkrpbp</i>.</p>
