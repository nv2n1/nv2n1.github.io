---
title: "modulemaker(1)"
name: "modulemaker"
section: "1"
letter: "m"
url: "/docs/linux/man/1-modulemaker/"
description: "modulemaker – interactive interface to ExtUtils::ModuleMaker; replaces \"h2xs -AXn [module]\""
---

<p>modulemaker – interactive interface to ExtUtils::ModuleMaker; replaces &quot;h2xs -AXn [module]&quot;</p> <h2>VERSION</h2>
<p>This document references version 0.63 of modulemaker, released to CPAN on July 31 2018.</p> <h2>USAGE::Simple</h2> <h3>Easy</h3>
<p>At the command-prompt, simply call:</p>

<pre>    % modulemaker
</pre>
<p>... and answer each question.</p> <h3>Not So Easy, But More Geeky</h3>
<p>At the command-prompt, call &quot;modulemaker&quot; with as many options as you can type correctly:</p>

<pre>    modulemaker [-CIPVbch] [-n module_name] [-a abstract]
        [-u author_name] [-p author_CPAN_ID] [-o organization]
        [-w author_website] [-e author_e-mail]
        [-l license_name] [-v version] [-s save_selections_as_defaults ]
</pre>
<p>Type &quot;modulemaker -h&quot; at the command-prompt for long options and more complete descriptions.</p> <h3>Mix and Match</h3>
<p>You can specify some of the arguments on the command-line and then -- assuming you don't include the &quot;-I&quot; option -- <i>modulemaker</i> will then switch to interactive mode so that you can finish entering arguments at the prompts.</p> <h2>USAGE::More</h2> <h3>Menus</h3>
<p>After calling &quot;modulemaker&quot; at the command-prompt, you will be presented with a series of menus looking something like this:</p>
<p><i>Main Menu</i></p>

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
<p>In many cases you make your selection by typing a single letter or number and hitting the &quot;Return&quot; key. In the remaining cases, you have to type what you want.</p>
<p>Note that in the Main Menu:</p>
<ul> <li>G <p>&quot;G&quot; generates the directories and files requested, then exits.</p> </li> <li>H <p>&quot;H&quot; generates the directories and files requested, saves the values you have entered (with the exception of the module's name and abstract) in a personal defaults file, then exits. (See the documentation for ExtUtils::ModuleMaker for a more complete discussion of this feature.)</p> </li> <li>X <p>&quot;X&quot; exits without generating directories or file.</p> </li>
</ul>
<p><i>Author Menu</i></p>

<pre>  ------------------------
  modulemaker: Author Menu
      Feature       Current Value
  N - Author        'A. U. Thor'
  C - CPAN ID       'MODAUTHOR'
  O - Organization  'XYZ Corp.'
  W - Website       'http://a.galaxy.far.far.away/modules'
  E - Email         'a.u.thor@a.galaxy.far.far.away'
  R - Return to main menu
  X - Exit immediately
  Please choose which feature you would like to edit:
</pre>
<p>The values you enter here to override the Current Values may be good choices for the &quot;H&quot; 'save selections as defaults' feature in the Main Menu.</p>
<p>Note that you cannot generate directories or files from this menu. You must return (&quot;R&quot;) to the Main Menu first. You can, however, bail out of the program from this menu with &quot;X&quot;.</p>
<p><i>License Menu</i></p>

<pre>  ------------------------
  modulemaker: License Menu
  ModuleMaker provides many licenes to choose from, many of them approved by
  opensource.org.
          License Name
  1       Apache Software License (1.1)
  2       Artistic License
  3       Artistic License w/ Aggregation
  4       BSD License
  5       BSD License(Raw)
  6       CVW - MITRE Collaborative Virtual Workspace
  7       GPL - General Public License (2)
  8       IBM Public License Version (1.0)
  9       Intel (BSD+)
  10      Jabber (1.0)
  11      LGPL - GNU Lesser General Public License (2.1)
  12      MIT License
  13      Mozilla Public License (1.0)
  14      Mozilla Public License (1.1)
  15      Nethack General Public License
  16      Nokia Open Source License(1.0a)
  17      Python License
  18      Q Public License (1.0)
  19      Ricoh Source Code Public License (1.0)
  20***   Same terms as Perl itself
  21      Sun Internet Standards Source License
  22      The Sleepycat License
  23      Vovida Software License (1.0)
  24      zlib/libpng License
  25      Loose Lips License (1.0)
  # - Enter the number of the license you want to use
  C - Display the Copyright
  L - Display the License
  R - Return to main menu
  X - Exit immediately
  Please choose which license you would like to use:
</pre>
<p><i>Directives Menu</i></p>

<pre>  ------------------------
 
  modulemaker: Directives Menu
 
      Feature           Current Value
  C - Compact          '0'
  V - Verbose          '0'
  D - Include POD      '1'
  N - Include new      '1'
  H - History in POD   '0'
  P - Permissions      '0755 - 493'
 
  R - Return to main menu
  X - Exit immediately
 
  Please choose which feature you would like to edit:
</pre>
<p>As with the Author Menu above, the values you enter here to override the Current Values may be good choices for the &quot;H&quot; 'save selections as defaults' feature in the Main Menu.</p>
<p><i>Build System Menu</i></p>

<pre>  ------------------------
  Here is the current build system:
  ExtUtils::MakeMaker
  E - ExtUtils::MakeMaker
  B - Module::Build
  P - Module::Build and proxy Makefile.PL
  R - Return to main menu
  X - Exit immediately
  Please choose which build system you would like to use:
</pre> <h3>Features Currently Supported with Command-Line Options</h3>
<p>Short options; long options in parentheses. In the long options, hyphens ('&quot;-&quot;') can generally be used where you see underscores ('&quot;_&quot;').</p>
<ul> <li>-a (--abstract) <p>Specify (in quotes) an abstract for this extension</p> </li> <li>-b (--build_system) <p>Specify Module::Build for the build system for this extension; default is ExtUtils::MakeMaker</p> </li> <li>-c (--compact) <p>Flag for compact base directory name</p> </li> <li>-C (--changes_in_pod) <p>Omit creating the Changes file, add HISTORY heading to stub POD</p> </li> <li>-d (--alt_build) <p>Name of Perl module whose methods will override defaults provided in <i>ExtUtils/ModuleMaker.pm</i> and <i>ExtUtils/ModuleMaker/StandardText.pm</i>.</p> </li> <li>-e (--email) <p>Specify author's e-mail address</p> </li> <li>-h (--help) <p>Display this help message</p> </li> <li>-I (--no_interactive) <p>Disable INTERACTIVE mode, the command line arguments better be complete</p> </li> <li>-l (--license) <p>Specify a license for this extension</p> </li> <li>-n (--name) <p>Specify a name to use for the extension (required); note that this is the module's name, not the author's.</p> </li> <li>-o (--organization) <p>Specify (in quotes) author's organization</p> </li> <li>-p (--cpanid) <p>Specify author's CPAN ID</p> </li> <li>-P (--no_pod) <p>Omit the stub POD section</p> </li> <li>-q (--no_new_method) <p>Do not include a constructor (&quot;new()&quot;) in the <i>*.pm</i> file.</p> </li> <li>-r (--permissions) <p>Set permissions.</p> </li> <li>-s (--save_as_defaults) <p>Save the selections entered (either as command-line options or as responses to <i>modulemaker</i>'s prompts) as your new personal defaults. These will be the values provided by ExtUtils::ModuleMaker or <i>modulemaker</i> the next time you invoke either one of them.</p> </li> <li>-u (--author) <p>Specify (in quotes) author's name</p> </li> <li>-v (--version) <p>Specify a version number for this extension</p> </li> <li>-V (--verbose) <p>Flag for verbose messages during module creation</p> </li> <li>-w (--website) <p>Specify author's web site</p> </li>
</ul>
<p>The code handling the processing of these options is found in package ExtUtils::ModuleMaker::Opts.</p> <h2>AUTHOR</h2>
<p>ExtUtils::ModuleMaker was originally written in 2001-02 by R. Geoffrey Avery (modulemaker [at] PlatypiVentures [dot] com). Since version 0.33 (July 2005) it has been maintained by James E. Keenan (jkeenan [at] cpan [dot] org).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2002 R. Geoffrey Avery. Revisions from v0.33 forward (c) 2005-2018 James E. Keenan. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><i>ExtUtils::ModuleMaker</i>, <i>ExtUtils::ModuleMaker::StandardText</i>, <i>perlnewmod</i>, <i>h2xs</i>.</p>
