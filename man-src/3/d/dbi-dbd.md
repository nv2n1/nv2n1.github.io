---
title: "DBI::DBD(3)"
name: "dbi-dbd"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-dbd/"
description: "DBI::DBD – Perl DBI Database Driver Writer's Guide"
---

<p>DBI::DBD – Perl DBI Database Driver Writer's Guide</p> <h2>SYNOPSIS</h2>
<pre><code>  perldoc DBI::DBD</code></pre><h3>Version and volatility</h3><p>This document is still a minimal draft which is in need of further work.</p><pre><code>Please read the DBI documentation first and fully. Then look at the implementation of some high-profile and regularly maintained drivers like DBD::Oracle, DBD::ODBC, DBD::Pg etc. (Those are in no particular order.)</code></pre><p>Then reread the DBI specification and the code of those drivers again as you're reading this. It'll help. Where this document and the driver code differ it's likely that the driver code is more correct, especially if multiple drivers do the same thing.</p><p>This document is a patchwork of contributions from various authors. More contributions (preferably as patches) are very welcome.</p><h2>DESCRIPTION</h2>
<p>This document is primarily intended to help people writing new database drivers for the Perl Database Interface (Perl DBI). It may also help others interested in discovering why the internals of a <b>DBD</b> driver are written the way they are.</p>
<p>This is a guide. Few (if any) of the statements in it are completely authoritative under all possible circumstances. This means you will need to use judgement in applying the guidelines in this document. If in <i>any</i> doubt at all, please do contact the <i>dbi-dev</i> mailing list (details given below) where Tim Bunce and other driver authors can help.</p> <h2>CREATING A NEW DRIVER</h2>
<p>The first rule for creating a new database driver for the Perl DBI is very simple: <b>DON'T!</b></p>
<p>There is usually a driver already available for the database you want to use, almost regardless of which database you choose. Very often, the database will provide an ODBC driver interface, so you can often use <b>DBD::ODBC</b> to access the database. This is typically less convenient on a Unix box than on a Microsoft Windows box, but there are numerous options for ODBC driver managers on Unix too, and very often the ODBC driver is provided by the database supplier.</p>
<p>Before deciding that you need to write a driver, do your homework to ensure that you are not wasting your energies.</p>
<p>[As of December 2002, the consensus is that if you need an ODBC driver manager on Unix, then the unixODBC driver (available from &lt;http://www.unixodbc.org/&gt;) is the way to go.]</p>
<p>The second rule for creating a new database driver for the Perl DBI is also very simple: <b>Don't -- get someone else to do it for you!</b></p>
<p>Nevertheless, there are occasions when it is necessary to write a new driver, often to use a proprietary language or API to access the database more swiftly, or more comprehensively, than an ODBC driver can. Then you should read this document very carefully, but with a suitably sceptical eye.</p>
<p>If there is something in here that does not make any sense, question it. You might be right that the information is bogus, but don't come to that conclusion too quickly.</p> <h3>URLs and mailing lists</h3>
<p>The primary web-site for locating <b>DBI</b> software and information is</p>

<pre>  http://dbi.perl.org/
</pre>
<p>There are two main and one auxiliary mailing lists for people working with <b>DBI</b>. The primary lists are <i>dbi-users@perl.org</i> for general users of <b>DBI</b> and <b>DBD</b> drivers, and <i>dbi-dev@perl.org</i> mainly for <b>DBD</b> driver writers (don't join the <i>dbi-dev</i> list unless you have a good reason). The auxiliary list is <i>dbi-announce@perl.org</i> for announcing new releases of <b>DBI</b> or <b>DBD</b> drivers.</p>
<p>You can join these lists by accessing the web-site &lt;http://dbi.perl.org/&gt;. The lists are closed so you cannot send email to any of the lists unless you join the list first.</p>
<p>You should also consider monitoring the <i>comp.lang.perl.*</i> newsgroups, especially <i>comp.lang.perl.modules</i>.</p> <h3>The Cheetah book</h3>
<p>The definitive book on Perl DBI is the Cheetah book, so called because of the picture on the cover. Its proper title is '<i>Programming the</i> <i>Perl DBI: Database programming with Perl</i>' by Alligator Descartes and Tim Bunce, published by O'Reilly Associates, February 2000, ISBN 1-56592-699-4. Buy it now if you have not already done so, and read it.</p> <h3>Locating drivers</h3>
<p>Before writing a new driver, it is in your interests to find out whether there already is a driver for your database. If there is such a driver, it would be much easier to make use of it than to write your own!</p>
<p>The primary web-site for locating Perl software is &lt;http://search.cpan.org/&gt;. You should look under the various modules listings for the software you are after. For example:</p>

<pre>  http://search.cpan.org/modlist/Database_Interfaces
</pre>
<p>Follow the <b>DBD::</b> and <b>DBIx::</b> links at the top to see those subsets.</p>
<p>See the <b>DBI</b> docs for information on <b>DBI</b> web sites and mailing lists.</p> <h3>Registering a new driver</h3>
<p>Before going through any official registration process, you will need to establish that there is no driver already in the works. You'll do that by asking the <b>DBI</b> mailing lists whether there is such a driver available, or whether anybody is working on one.</p>
<p>When you get the go ahead, you will need to establish the name of the driver and a prefix for the driver. Typically, the name is based on the name of the database software it uses, and the prefix is a contraction of that. Hence, <b>DBD::Oracle</b> has the name <i>Oracle</i> and the prefix '<i>ora_</i>'. The prefix must be lowercase and contain no underscores other than the one at the end.</p>
<p>This information will be recorded in the <b>DBI</b> module. Apart from documentation purposes, registration is a prerequisite for installing private methods.</p>
<p>If you are writing a driver which will not be distributed on CPAN, then you should choose a prefix beginning with '<i>x_</i>', to avoid potential prefix collisions with drivers registered in the future. Thus, if you wrote a non-CPAN distributed driver called <b>DBD::CustomDB</b>, the prefix might be '<i>x_cdb_</i>'.</p>
<p>This document assumes you are writing a driver called <b>DBD::Driver</b>, and that the prefix '<i>drv_</i>' is assigned to the driver.</p> <h3>Two styles of database driver</h3>
<p>There are two distinct styles of database driver that can be written to work with the Perl DBI.</p>
<p>Your driver can be written in pure Perl, requiring no C compiler. When feasible, this is the best solution, but most databases are not written in such a way that this can be done. Some examples of pure Perl drivers are <b>DBD::File</b> and <b>DBD::CSV</b>.</p>
<p>Alternatively, and most commonly, your driver will need to use some C code to gain access to the database. This will be classified as a C/XS driver.</p> <h3>What code will you write?</h3>
<p>There are a number of files that need to be written for either a pure Perl driver or a C/XS driver. There are no extra files needed only by a pure Perl driver, but there are several extra files needed only by a C/XS driver.</p>
<p><i>Files common to pure Perl and C/XS drivers</i></p>
<p>Assuming that your driver is called <b>DBD::Driver</b>, these files are:</p>
<ul> <li><i>Makefile.PL</i></li> <li><i>META.yml</i></li> <li><i>README</i></li> <li><i>MANIFEST</i></li> <li><i>Driver.pm</i></li> <li><i>lib/Bundle/DBD/Driver.pm</i></li> <li><i>lib/DBD/Driver/Summary.pm</i></li> <li><i>t/*.t</i></li>
</ul>
<p>The first four files are mandatory. <i>Makefile.PL</i> is used to control how the driver is built and installed. The <i>README</i> file tells people who download the file about how to build the module and any prerequisite software that must be installed. The <i>MANIFEST</i> file is used by the standard Perl module distribution mechanism. It lists all the source files that need to be distributed with your module. <i>Driver.pm</i> is what is loaded by the <b>DBI</b> code; it contains the methods peculiar to your driver.</p>
<p>Although the <i>META.yml</i> file is not <b>required</b> you are advised to create one. Of particular importance are the <i>build_requires</i> and <i>configure_requires</i> attributes which newer CPAN modules understand. You use these to tell the CPAN module (and CPANPLUS) that your build and configure mechanisms require DBI. The best reference for META.yml (at the time of writing) is &lt;http://module-build.sourceforge.net/META-spec-v1.4.html&gt;. You can find a reasonable example of a <i>META.yml</i> in DBD::ODBC.</p>
<p>The <i>lib/Bundle/DBD/Driver.pm</i> file allows you to specify other Perl modules on which yours depends in a format that allows someone to type a simple command and ensure that all the pre-requisites are in place as well as building your driver.</p>
<p>The <i>lib/DBD/Driver/Summary.pm</i> file contains (an updated version of) the information that was included - or that would have been included - in the appendices of the Cheetah book as a summary of the abilities of your driver and the associated database.</p>
<p>The files in the <i>t</i> subdirectory are unit tests for your driver. You should write your tests as stringently as possible, while taking into account the diversity of installations that you can encounter:</p>
<ul> <li>Your tests should not casually modify operational databases.</li> <li>You should never damage existing tables in a database.</li> <li>You should code your tests to use a constrained name space within the database. For example, the tables (and all other named objects) that are created could all begin with '<i>dbd_drv_</i>'.</li> <li>At the end of a test run, there should be no testing objects left behind in the database.</li> <li>If you create any databases, you should remove them.</li> <li>If your database supports temporary tables that are automatically removed at the end of a session, then exploit them as often as possible.</li> <li>Try to make your tests independent of each other. If you have a test <i>t/t11dowhat.t</i> that depends upon the successful running of <i>t/t10thingamy.t</i>, people cannot run the single test case <i>t/t11dowhat.t</i>. Further, running <i>t/t11dowhat.t</i> twice in a row is likely to fail (at least, if <i>t/t11dowhat.t</i> modifies the database at all) because the database at the start of the second run is not what you saw at the start of the first run.</li> <li>Document in your <i>README</i> file what you do, and what privileges people need to do it.</li> <li>You can, and probably should, sequence your tests by including a test number before an abbreviated version of the test name; the tests are run in the order in which the names are expanded by shell-style globbing.</li> <li>It is in your interests to ensure that your tests work as widely as possible.</li>
</ul>
<p>Many drivers also install sub-modules <b>DBD::Driver::SubModule</b> for any of a variety of different reasons, such as to support the metadata methods (see the discussion of &quot;METADATA METHODS&quot; below). Such sub-modules are conventionally stored in the directory <i>lib/DBD/Driver</i>. The module itself would usually be in a file <i>SubModule.pm</i>. All such sub-modules should themselves be version stamped (see the discussions far below).</p>
<p><i>Extra files needed by C/XS drivers</i></p>
<p>The software for a C/XS driver will typically contain at least four extra files that are not relevant to a pure Perl driver.</p>
<ul> <li><i>Driver.xs</i></li> <li><i>Driver.h</i></li> <li><i>dbdimp.h</i></li> <li><i>dbdimp.c</i></li>
</ul>
<p>The <i>Driver.xs</i> file is used to generate C code that Perl can call to gain access to the C functions you write that will, in turn, call down onto your database software.</p>
<p>The <i>Driver.h</i> header is a stylized header that ensures you can access the necessary Perl and <b>DBI</b> macros, types, and function declarations.</p>
<p>The <i>dbdimp.h</i> is used to specify which functions have been implemented by your driver.</p>
<p>The <i>dbdimp.c</i> file is where you write the C code that does the real work of translating between Perl-ish data types and what the database expects to use and return.</p>
<p>There are some (mainly small, but very important) differences between the contents of <i>Makefile.PL</i> and <i>Driver.pm</i> for pure Perl and C/XS drivers, so those files are described both in the section on creating a pure Perl driver and in the section on creating a C/XS driver.</p>
<p>Obviously, you can add extra source code files to the list.</p> <h3>Requirements on a driver and driver writer</h3>
<p>To be remotely useful, your driver must be implemented in a format that allows it to be distributed via CPAN, the Comprehensive Perl Archive Network (&lt;http://www.cpan.org/&gt; and &lt;http://search.cpan.org&gt;). Of course, it is easier if you do not have to meet this criterion, but you will not be able to ask for much help if you do not do so, and no-one is likely to want to install your module if they have to learn a new installation mechanism.</p> <h2>CREATING A PURE PERL DRIVER</h2>
<p>Writing a pure Perl driver is surprisingly simple. However, there are some problems you should be aware of. The best option is of course picking up an existing driver and carefully modifying one method after the other.</p>
<p>Also look carefully at <b>DBD::AnyData</b> and <b>DBD::Template</b>.</p>
<p>As an example we take a look at the <b>DBD::File</b> driver, a driver for accessing plain files as tables, which is part of the <b>DBD::CSV</b> package.</p>
<p>The minimal set of files we have to implement are <i>Makefile.PL</i>, <i>README</i>, <i>MANIFEST</i> and <i>Driver.pm</i>.</p> <h3>Pure Perl version of Makefile.PL</h3>
<p>You typically start with writing <i>Makefile.PL</i>, a Makefile generator. The contents of this file are described in detail in the ExtUtils::MakeMaker man pages. It is definitely a good idea if you start reading them. At least you should know about the variables <i>CONFIGURE</i>, <i>DEFINED</i>, <i>PM</i>, <i>DIR</i>, <i>EXE_FILES</i>, <i>INC</i>, <i>LIBS</i>, <i>LINKTYPE</i>, <i>NAME</i>, <i>OPTIMIZE</i>, <i>PL_FILES</i>, <i>VERSION</i>, <i>VERSION_FROM</i>, <i>clean</i>, <i>depend</i>, <i>realclean</i> from the ExtUtils::MakeMaker man page: these are used in almost any <i>Makefile.PL</i>.</p>
<p>Additionally read the section on <i>Overriding MakeMaker Methods</i> and the descriptions of the <i>distcheck</i>, <i>disttest</i> and <i>dist</i> targets: They will definitely be useful for you.</p>
<p>Of special importance for <b>DBI</b> drivers is the <i>postamble</i> method from the ExtUtils::MM_Unix man page.</p>
<p>For Emacs users, I recommend the <i>libscan</i> method, which removes Emacs backup files (file names which end with a tilde '~') from lists of files.</p>
<p>Now an example, I use the word &quot;Driver&quot; wherever you should insert your driver's name:</p>

<pre>  # -*- perl -*-
  use ExtUtils::MakeMaker;
  WriteMakefile(
      dbd_edit_mm_attribs( {
          'NAME'         =&gt; 'DBD::Driver',
          'VERSION_FROM' =&gt; 'Driver.pm',
          'INC'          =&gt; '',
          'dist'         =&gt; { 'SUFFIX'   =&gt; '.gz',
                              'COMPRESS' =&gt; 'gzip -9f' },
          'realclean'    =&gt; { FILES =&gt; '*.xsi' },
          'PREREQ_PM'    =&gt; '1.03',
          'CONFIGURE'    =&gt; sub {
              eval {require DBI::DBD;};
              if ($@) {
                  warn $@;
                  exit 0;
              }
              my $dbi_arch_dir = dbd_dbi_arch_dir();
              if (exists($opts{INC})) {
                  return {INC =&gt; &quot;$opts{INC} -I$dbi_arch_dir&quot;};
              } else {
                  return {INC =&gt; &quot;-I$dbi_arch_dir&quot;};
              }
          }
      },
      { create_pp_tests =&gt; 1})
  );
  package MY;
  sub postamble { return main::dbd_postamble(@_); }
  sub libscan {
      my ($self, $path) = @_;
      ($path =~ m/\~$/) ? undef : $path;
  }
</pre>
<p>Note the calls to dbd_edit_mm_attribs() and dbd_postamble().</p>
<p>The second hash reference in the call to dbd_edit_mm_attribs() (containing create_pp_tests()) is optional; you should not use it unless your driver is a pure Perl driver (that is, it does not use C and XS code). Therefore, the call to dbd_edit_mm_attribs() is not relevant for C/XS drivers and may be omitted; simply use the (single) hash reference containing NAME etc as the only argument to WriteMakefile().</p>
<p>Note that the dbd_edit_mm_attribs() code will fail if you do not have a <i>t</i> sub-directory containing at least one test case.</p>
<p><i>PREREQ_PM</i> tells MakeMaker that DBI (version 1.03 in this case) is required for this module. This will issue a warning that DBI 1.03 is missing if someone attempts to install your DBD without DBI 1.03. See <i>CONFIGURE</i> below for why this does not work reliably in stopping cpan testers failing your module if DBI is not installed.</p>
<p><i>CONFIGURE</i> is a subroutine called by MakeMaker during &quot;WriteMakefile&quot;. By putting the &quot;require DBI::DBD&quot; in this section we can attempt to load DBI::DBD but if it is missing we exit with success. As we exit successfully without creating a Makefile when DBI::DBD is missing cpan testers will not report a failure. This may seem at odds with <i>PREREQ_PM</i> but <i>PREREQ_PM</i> does not cause &quot;WriteMakefile&quot; to fail (unless you also specify PREREQ_FATAL which is strongly discouraged by MakeMaker) so &quot;WriteMakefile&quot; would continue to call &quot;dbd_dbi_arch_dir&quot; and fail.</p>
<p>All drivers must use dbd_postamble() or risk running into problems.</p>
<p>Note the specification of <i>VERSION_FROM</i>; the named file (<i>Driver.pm</i>) will be scanned for the first line that looks like an assignment to <i>$VERSION</i><i></i>, and the subsequent text will be used to determine the version number. Note the commentary in ExtUtils::MakeMaker on the subject of correctly formatted version numbers.</p>
<p>If your driver depends upon external software (it usually will), you will need to add code to ensure that your environment is workable before the call to WriteMakefile(). If you need to check for the existence of an external library and perhaps modify <i>INC</i> to include the paths to where the external library header files are located and you cannot find the library or header files make sure you output a message saying they cannot be found but &quot;exit 0&quot; (success) <b>before</b> calling &quot;WriteMakefile&quot; or CPAN testers will fail your module if the external library is not found.</p>
<p>A full-fledged <i>Makefile.PL</i> can be quite large (for example, the files for <b>DBD::Oracle</b> and <b>DBD::Informix</b> are both over 1000 lines long, and the Informix one uses - and creates - auxiliary modules too).</p>
<p>See also ExtUtils::MakeMaker and ExtUtils::MM_Unix. Consider using CPAN::MakeMaker in place of <i>ExtUtils::MakeMaker</i>.</p> <h3>README</h3>
<p>The README file should describe what the driver is for, the pre-requisites for the build process, the actual build process, how to report errors, and who to report them to.</p>
<p>Users will find ways of breaking the driver build and test process which you would never even have dreamed to be possible in your worst nightmares. Therefore, you need to write this document defensively, precisely and concisely.</p>
<p>As always, use the <i>README</i> from one of the established drivers as a basis for your own; the version in <b>DBD::Informix</b> is worth a look as it has been quite successful in heading off problems.</p>
<ul> <li>Note that users will have versions of Perl and <b>DBI</b> that are both older and newer than you expected, but this will seldom cause much trouble. When it does, it will be because you are using features of <b>DBI</b> that are not supported in the version they are using.</li> <li>Note that users will have versions of the database software that are both older and newer than you expected. You will save yourself time in the long run if you can identify the range of versions which have been tested and warn about versions which are not known to be OK.</li> <li>Note that many people trying to install your driver will not be experts in the database software.</li> <li>Note that many people trying to install your driver will not be experts in C or Perl.</li>
</ul> <h3>MANIFEST</h3>
<p>The <i>MANIFEST</i> will be used by the Makefile's dist target to build the distribution tar file that is uploaded to CPAN. It should list every file that you want to include in your distribution, one per line.</p> <h3>lib/Bundle/DBD/Driver.pm</h3>
<p>The CPAN module provides an extremely powerful bundle mechanism that allows you to specify pre-requisites for your driver.</p>
<p>The primary pre-requisite is <b>Bundle::DBI</b>; you may want or need to add some more. With the bundle set up correctly, the user can type:</p>

<pre>        perl -MCPAN -e 'install Bundle::DBD::Driver'
</pre>
<p>and Perl will download, compile, test and install all the Perl modules needed to build your driver.</p>
<p>The prerequisite modules are listed in the &quot;CONTENTS&quot; section, with the official name of the module followed by a dash and an informal name or description.</p>
<ul> <li>Listing <b>Bundle::DBI</b> as the main pre-requisite simplifies life.</li> <li>Don't forget to list your driver.</li> <li>Note that unless the DBMS is itself a Perl module, you cannot list it as a pre-requisite in this file.</li> <li>You should keep the version of the bundle the same as the version of your driver.</li> <li>You should add configuration management, copyright, and licensing information at the top.</li>
</ul>
<p>A suitable skeleton for this file is shown below.</p>

<pre>  package Bundle::DBD::Driver;
  $VERSION = '0.01';
  1;
  __END__
  =head1 NAME
  Bundle::DBD::Driver - A bundle to install all DBD::Driver related modules
  =head1 SYNOPSIS
  C&lt;perl -MCPAN -e 'install Bundle::DBD::Driver'&gt;
  =head1 CONTENTS
  Bundle::DBI  - Bundle for DBI by TIMB (Tim Bunce)
  DBD::Driver  - DBD::Driver by YOU (Your Name)
  =head1 DESCRIPTION
  This bundle includes all the modules used by the Perl Database
  Interface (DBI) driver for Driver (DBD::Driver), assuming the
  use of DBI version 1.13 or later, created by Tim Bunce.
  If you've not previously used the CPAN module to install any
  bundles, you will be interrogated during its setup phase.
  But when you've done it once, it remembers what you told it.
  You could start by running:
    C&lt;perl -MCPAN -e 'install Bundle::CPAN'&gt;
  =head1 SEE ALSO
  Bundle::DBI
  =head1 AUTHOR
  Your Name E&lt;lt&gt;F&lt;you@yourdomain.com&gt;E&lt;gt&gt;
  =head1 THANKS
  This bundle was created by ripping off Bundle::libnet created by
  Graham Barr E&lt;lt&gt;F&lt;gbarr@ti.com&gt;E&lt;gt&gt;, and radically simplified
  with some information from Jochen Wiedmann E&lt;lt&gt;F&lt;joe@ispsoft.de&gt;E&lt;gt&gt;.
  The template was then included in the DBI::DBD documentation by
  Jonathan Leffler E&lt;lt&gt;F&lt;jleffler@informix.com&gt;E&lt;gt&gt;.
  =cut
</pre> <h3>lib/DBD/Driver/Summary.pm</h3>
<p>There is no substitute for taking the summary file from a driver that was documented in the Perl book (such as <b>DBD::Oracle</b> or <b>DBD::Informix</b> or <b>DBD::ODBC</b>, to name but three), and adapting it to describe the facilities available via <b>DBD::Driver</b> when accessing the Driver database.</p> <h3>Pure Perl version of Driver.pm</h3>
<p>The <i>Driver.pm</i> file defines the Perl module <b>DBD::Driver</b> for your driver. It will define a package <b>DBD::Driver</b> along with some version information, some variable definitions, and a function driver() which will have a more or less standard structure.</p>
<p>It will also define three sub-packages of <b>DBD::Driver</b>:</p>
<dl> 
<dt>DBD::Driver::dr</dt> 
<dd>with methods connect(), data_sources() and disconnect_all();</dd> 
<dt>DBD::Driver::db</dt> 
<dd>with methods such as prepare();</dd> 
<dt>DBD::Driver::st</dt> 
<dd>with methods such as execute() and fetch().</dd>
</dl>
<p>The <i>Driver.pm</i> file will also contain the documentation specific to <b>DBD::Driver</b> in the format used by perldoc.</p>
<p>In a pure Perl driver, the <i>Driver.pm</i> file is the core of the implementation. You will need to provide all the key methods needed by <b>DBI</b>.</p>
<p>Now let's take a closer look at an excerpt of <i>File.pm</i> as an example. We ignore things that are common to any module (even non-DBI modules) or really specific to the <b>DBD::File</b> package.</p>
<p><i>The DBD::Driver package</i></p>
<p>The header</p>

<pre>  package DBD::File;
  use strict;
  our $VERSION = &quot;1.23.00&quot;  # Version number of DBD::File
</pre>
<p>This is where the version number of your driver is specified, and is where <i>Makefile.PL</i> looks for this information. Please ensure that any other modules added with your driver are also version stamped so that CPAN does not get confused.</p>
<p>It is recommended that you use a two-part (1.23) or three-part (1.23.45) version number. Also consider the CPAN system, which gets confused and considers version 1.10 to precede version 1.9, so that using a raw CVS, RCS or SCCS version number is probably not appropriate (despite being very common).</p>
<p>For Subversion you could use:</p>

<pre>  our $VERSION = &quot;12.012346&quot;;
</pre>
<p>(use lots of leading zeros on the second portion so if you move the code to a shared repository like svn.perl.org the much larger revision numbers won't cause a problem, at least not for a few years). For RCS or CVS you can use:</p>

<pre>  our $VERSION = &quot;11.22&quot;;
</pre>
<p>which pads out the fractional part with leading zeros so all is well (so long as you don't go past x.99)</p>

<pre>  our $drh = undef;         # holds driver handle once initialized
</pre>
<p>This is where the driver handle will be stored, once created. Note that you may assume there is only one handle for your driver.</p>
<p>The driver constructor</p>
<p>The driver() method is the driver handle constructor. Note that the driver() method is in the <b>DBD::Driver</b> package, not in one of the sub-packages <b>DBD::Driver::dr</b>, <b>DBD::Driver::db</b>, or <b>DBD::Driver::db</b>.</p>

<pre>  sub driver
  {
      return $drh if $drh;      # already created - return same one
      my ($class, $attr) = @_;
      $class .= &quot;::dr&quot;;
      DBD::Driver::db-&gt;install_method('drv_example_dbh_method');
      DBD::Driver::st-&gt;install_method('drv_example_sth_method');
      # not a 'my' since we use it above to prevent multiple drivers
      $drh = DBI::_new_drh($class, {
              'Name'        =&gt; 'File',
              'Version'     =&gt; $VERSION,
              'Attribution' =&gt; 'DBD::File by Jochen Wiedmann',
          })
          or return undef;
      return $drh;
  }
</pre>
<p>This is a reasonable example of how <b>DBI</b> implements its handles. There are three kinds: <b>driver handles</b> (typically stored in <i>$drh</i><i></i>; from now on called <i>drh</i> or <i></i><i>$drh</i><i></i>), <b>database handles</b> (from now on called <i>dbh</i> or <i></i><i>$dbh</i><i></i>) and <b>statement handles</b> (from now on called <i>sth</i> or <i></i><i>$sth</i><i></i>).</p>
<p>The prototype of DBI::_new_drh() is</p>

<pre>  $drh = DBI::_new_drh($class, $public_attrs, $private_attrs);
</pre>
<p>with the following arguments:</p>
<dl> 
<dt><i>$class</i><i></i></dt> 
<dd>is typically the class for your driver, (for example, &quot;DBD::File::dr&quot;), passed as the first argument to the driver() method.</dd> 
<dt><i>$public_attrs</i><i></i></dt> 
<dd>is a hash ref to attributes like <i>Name</i>, <i>Version</i>, and <i>Attribution</i>. These are processed and used by <b>DBI</b>. You had better not make any assumptions about them nor should you add private attributes here.</dd> 
<dt><i>$private_attrs</i><i></i></dt> 
<dd>This is another (optional) hash ref with your private attributes. <b>DBI</b> will store them and otherwise leave them alone.</dd>
</dl>
<p>The DBI::_new_drh() method and the driver() method both return &quot;undef&quot; for failure (in which case you must look at <i>$DBI::err</i><i></i> and <i></i><i>$DBI::errstr</i><i></i> for the failure information, because you have no driver handle to use).</p>
<p>Using <b>install_method()</b> to expose driver-private methods</p>

<pre>    DBD::Foo::db-&gt;install_method($method_name, \%attr);
</pre>
<p>Installs the driver-private method named by $method_name into the DBI method dispatcher so it can be called directly, avoiding the need to use the <b>func()</b> method.</p>
<p>It is called as a static method on the driver class to which the method belongs. The method name must begin with the corresponding registered driver-private prefix. For example, for DBD::Oracle $method_name must being with '&quot;ora_&quot;', and for DBD::AnyData it must begin with '&quot;ad_&quot;'.</p>
<p>The &quot;\%attr&quot; attributes can be used to provide fine control over how the DBI dispatcher handles the dispatching of the method. However it's undocumented at the moment. See the IMA_* #define's in DBI.xs and the O=&gt;0x000x values in the initialization of %DBI::DBI_methods in DBI.pm. (Volunteers to polish up and document the interface are very welcome to get in touch via dbi-dev@perl.org).</p>
<p>Methods installed using install_method default to the standard error handling behaviour for DBI methods: clearing err and errstr before calling the method, and checking for errors to trigger RaiseError etc. on return. This differs from the default behaviour of <b>func()</b>.</p>
<p>Note for driver authors: The DBD::Foo::xx-&gt;install_method call won't work until the class-hierarchy has been setup. Normally the DBI looks after that just after the driver is loaded. This means <b>install_method()</b> can't be called at the time the driver is loaded unless the class-hierarchy is set up first. The way to do that is to call the <b>setup_driver()</b> method:</p>

<pre>    DBI-&gt;setup_driver('DBD::Foo');
</pre>
<p>before using <b>install_method()</b>.</p>
<p>The CLONE special subroutine</p>
<p>Also needed here, in the <b>DBD::Driver</b> package, is a CLONE() method that will be called by perl when an interpreter is cloned. All your CLONE() method needs to do, currently, is clear the cached <i>$drh</i><i></i> so the new interpreter won't start using the cached <i></i><i>$drh</i><i></i> from the old interpreter:</p>

<pre>  sub CLONE {
    undef $drh;
  }
</pre>
<p>See &lt;http://search.cpan.org/dist/perl/pod/perlmod.pod#Making_your_module_threadsafe&gt; for details.</p>
<p><i>The DBD::Driver::dr package</i></p>
<p>The next lines of code look as follows:</p>

<pre>  package DBD::Driver::dr; # ====== DRIVER ======
  $DBD::Driver::dr::imp_data_size = 0;
</pre>
<p>Note that no <i>@ISA</i><i></i> is needed here, or for the other <b>DBD::Driver::*</b> classes, because the <b>DBI</b> takes care of that for you when the driver is loaded.</p>

<pre> *FIX ME* Explain what the imp_data_size is, so that implementors aren't
 practicing cargo-cult programming.
</pre>
<p>The database handle constructor</p>
<p>The database handle constructor is the driver's (hence the changed namespace) connect() method:</p>

<pre>  sub connect
  {
      my ($drh, $dr_dsn, $user, $auth, $attr) = @_;
      # Some database specific verifications, default settings
      # and the like can go here. This should only include
      # syntax checks or similar stuff where it's legal to
      # 'die' in case of errors.
      # For example, many database packages requires specific
      # environment variables to be set; this could be where you
      # validate that they are set, or default them if they are not set.
      my $driver_prefix = &quot;drv_&quot;; # the assigned prefix for this driver
      # Process attributes from the DSN; we assume ODBC syntax
      # here, that is, the DSN looks like var1=val1;...;varN=valN
      foreach my $var ( split /;/, $dr_dsn ) {
          my ($attr_name, $attr_value) = split '=', $var, 2;
          return $drh-&gt;set_err($DBI::stderr, &quot;Can't parse DSN part '$var'&quot;)
              unless defined $attr_value;
          # add driver prefix to attribute name if it doesn't have it already
          $attr_name = $driver_prefix.$attr_name
              unless $attr_name =~ /^$driver_prefix/o;
          # Store attribute into %$attr, replacing any existing value.
          # The DBI will STORE() these into $dbh after we've connected
          $attr-&gt;{$attr_name} = $attr_value;
      }
      # Get the attributes we'll use to connect.
      # We use delete here because these no need to STORE them
      my $db = delete $attr-&gt;{drv_database} || delete $attr-&gt;{drv_db}
          or return $drh-&gt;set_err($DBI::stderr, &quot;No database name given in DSN '$dr_dsn'&quot;);
      my $host = delete $attr-&gt;{drv_host} || 'localhost';
      my $port = delete $attr-&gt;{drv_port} || 123456;
      # Assume you can attach to your database via drv_connect:
      my $connection = drv_connect($db, $host, $port, $user, $auth)
          or return $drh-&gt;set_err($DBI::stderr, &quot;Can't connect to $dr_dsn: ...&quot;);
      # create a 'blank' dbh (call superclass constructor)
      my ($outer, $dbh) = DBI::_new_dbh($drh, { Name =&gt; $dr_dsn });
      $dbh-&gt;STORE('Active', 1 );
      $dbh-&gt;{drv_connection} = $connection;
      return $outer;
  }
</pre>
<p>This is mostly the same as in the <i>driver handle constructor</i> above. The arguments are described in DBI.</p>
<p>The constructor DBI::_new_dbh() is called, returning a database handle. The constructor's prototype is:</p>

<pre>  ($outer, $inner) = DBI::_new_dbh($drh, $public_attr, $private_attr);
</pre>
<p>with similar arguments to those in the <i>driver handle constructor</i>, except that the <i>$class</i><i></i> is replaced by <i></i><i>$drh</i><i></i>. The <i>Name</i> attribute is a standard <b>DBI</b> attribute (see &quot;Database Handle Attributes&quot; in DBI).</p>
<p>In scalar context, only the outer handle is returned.</p>
<p>Note the use of the STORE() method for setting the <i>dbh</i> attributes. That's because within the driver code, the handle object you have is the 'inner' handle of a tied hash, not the outer handle that the users of your driver have.</p>
<p>Because you have the inner handle, tie magic doesn't get invoked when you get or set values in the hash. This is often very handy for speed when you want to get or set simple non-special driver-specific attributes.</p>
<p>However, some attribute values, such as those handled by the <b>DBI</b> like <i>PrintError</i>, don't actually exist in the hash and must be read via &quot;$h-&gt;FETCH($attrib)&quot; and set via &quot;$h-&gt;STORE($attrib, $value)&quot;. If in any doubt, use these methods.</p>
<p>The <b>data_sources()</b> method</p>
<p>The data_sources() method must populate and return a list of valid data sources, prefixed with the &quot;<i>dbi:Driver</i>&quot; incantation that allows them to be used in the first argument of the &quot;DBI-&gt;connect()&quot; method. An example of this might be scanning the <i>$HOME</i><i>/.odbcini</i> file on Unix for ODBC data sources (DSNs).</p>
<p>As a trivial example, consider a fixed list of data sources:</p>

<pre>  sub data_sources
  {
      my($drh, $attr) = @_;
      my(@list) = ();
      # You need more sophisticated code than this to set @list...
      push @list, &quot;dbi:Driver:abc&quot;;
      push @list, &quot;dbi:Driver:def&quot;;
      push @list, &quot;dbi:Driver:ghi&quot;;
      # End of code to set @list
      return @list;
  }
</pre>
<p>The <b>disconnect_all()</b> method</p>
<p>If you need to release any resources when the driver is unloaded, you can provide a disconnect_all method.</p>
<p>Other driver handle methods</p>
<p>If you need any other driver handle methods, they can follow here.</p>
<p>Error handling</p>
<p>It is quite likely that something fails in the connect method. With <b>DBD::File</b> for example, you might catch an error when setting the current directory to something not existent by using the (driver-specific) <i>f_dir</i> attribute.</p>
<p>To report an error, you use the set_err() method:</p>

<pre>  $h-&gt;set_err($err, $errmsg, $state);
</pre>
<p>This will ensure that the error is recorded correctly and that <i>RaiseError</i> and <i>PrintError</i> etc are handled correctly.</p>
<p>Typically you'll always use the method instance, aka your method's first argument.</p>
<p>As set_err() always returns &quot;undef&quot; your error handling code can usually be simplified to something like this:</p>

<pre>  return $h-&gt;set_err($err, $errmsg, $state) if ...;
</pre>
<p><i>The DBD::Driver::db package</i></p>

<pre>  package DBD::Driver::db; # ====== DATABASE ======
  $DBD::Driver::db::imp_data_size = 0;
</pre>
<p>The statement handle constructor</p>
<p>There's nothing much new in the statement handle constructor, which is the prepare() method:</p>

<pre>  sub prepare
  {
      my ($dbh, $statement, @attribs) = @_;
      # create a 'blank' sth
      my ($outer, $sth) = DBI::_new_sth($dbh, { Statement =&gt; $statement });
      $sth-&gt;STORE('NUM_OF_PARAMS', ($statement =~ tr/?//));
      $sth-&gt;{drv_params} = [];
      return $outer;
  }
</pre>
<p>This is still the same -- check the arguments and call the super class constructor DBI::_new_sth(). Again, in scalar context, only the outer handle is returned. The <i>Statement</i> attribute should be cached as shown.</p>
<p>Note the prefix <i>drv_</i> in the attribute names: it is required that all your private attributes use a lowercase prefix unique to your driver. As mentioned earlier in this document, the <b>DBI</b> contains a registry of known driver prefixes and may one day warn about unknown attributes that don't have a registered prefix.</p>
<p>Note that we parse the statement here in order to set the attribute <i>NUM_OF_PARAMS</i>. The technique illustrated is not very reliable; it can be confused by question marks appearing in quoted strings, delimited identifiers or in SQL comments that are part of the SQL statement. We could set <i>NUM_OF_PARAMS</i> in the execute() method instead because the <b>DBI</b> specification explicitly allows a driver to defer this, but then the user could not call bind_param().</p>
<p>Transaction handling</p>
<p>Pure Perl drivers will rarely support transactions. Thus your commit() and rollback() methods will typically be quite simple:</p>

<pre>  sub commit
  {
      my ($dbh) = @_;
      if ($dbh-&gt;FETCH('Warn')) {
          warn(&quot;Commit ineffective while AutoCommit is on&quot;);
      }
      0;
  }
  sub rollback {
      my ($dbh) = @_;
      if ($dbh-&gt;FETCH('Warn')) {
          warn(&quot;Rollback ineffective while AutoCommit is on&quot;);
      }
      0;
  }
</pre>
<p>Or even simpler, just use the default methods provided by the <b>DBI</b> that do nothing except return &quot;undef&quot;.</p>
<p>The <b>DBI</b>'s default begin_work() method can be used by inheritance.</p>
<p>The <b>STORE()</b> and <b>FETCH()</b> methods</p>
<p>These methods (that we have already used, see above) are called for you, whenever the user does a:</p>

<pre>  $dbh-&gt;{$attr} = $val;
</pre>
<p>or, respectively,</p>

<pre>  $val = $dbh-&gt;{$attr};
</pre>
<p>See perltie for details on tied hash refs to understand why these methods are required.</p>
<p>The <b>DBI</b> will handle most attributes for you, in particular attributes like <i>RaiseError</i> or <i>PrintError</i>. All you have to do is handle your driver's private attributes and any attributes, like <i>AutoCommit</i> and <i>ChopBlanks</i>, that the <b>DBI</b> can't handle for you.</p>
<p>A good example might look like this:</p>

<pre>  sub STORE
  {
      my ($dbh, $attr, $val) = @_;
      if ($attr eq 'AutoCommit') {
          # AutoCommit is currently the only standard attribute we have
          # to consider.
          if (!$val) { die &quot;Can't disable AutoCommit&quot;; }
          return 1;
      }
      if ($attr =~ m/^drv_/) {
          # Handle only our private attributes here
          # Note that we could trigger arbitrary actions.
          # Ideally we should warn about unknown attributes.
          $dbh-&gt;{$attr} = $val; # Yes, we are allowed to do this,
          return 1;             # but only for our private attributes
      }
      # Else pass up to DBI to handle for us
      $dbh-&gt;SUPER::STORE($attr, $val);
  }
  sub FETCH
  {
      my ($dbh, $attr) = @_;
      if ($attr eq 'AutoCommit') { return 1; }
      if ($attr =~ m/^drv_/) {
          # Handle only our private attributes here
          # Note that we could trigger arbitrary actions.
          return $dbh-&gt;{$attr}; # Yes, we are allowed to do this,
                                # but only for our private attributes
      }
      # Else pass up to DBI to handle
      $dbh-&gt;SUPER::FETCH($attr);
  }
</pre>
<p>The <b>DBI</b> will actually store and fetch driver-specific attributes (with all lowercase names) without warning or error, so there's actually no need to implement driver-specific any code in your FETCH() and STORE() methods unless you need extra logic/checks, beyond getting or setting the value.</p>
<p>Unless your driver documentation indicates otherwise, the return value of the STORE() method is unspecified and the caller shouldn't use that value.</p>
<p>Other database handle methods</p>
<p>As with the driver package, other database handle methods may follow here. In particular you should consider a (possibly empty) disconnect() method and possibly a quote() method if <b>DBI</b>'s default isn't correct for you. You may also need the type_info_all() and get_info() methods, as described elsewhere in this document.</p>
<p>Where reasonable use &quot;$h-&gt;SUPER::foo()&quot; to call the <b>DBI</b>'s method in some or all cases and just wrap your custom behavior around that.</p>
<p>If you want to use private trace flags you'll probably want to be able to set them by name. To do that you'll need to define a parse_trace_flag() method (note that's &quot;parse_trace_flag&quot;, singular, not &quot;parse_trace_flags&quot;, plural).</p>

<pre>  sub parse_trace_flag {
      my ($h, $name) = @_;
      return 0x01000000 if $name eq 'foo';
      return 0x02000000 if $name eq 'bar';
      return 0x04000000 if $name eq 'baz';
      return 0x08000000 if $name eq 'boo';
      return 0x10000000 if $name eq 'bop';
      return $h-&gt;SUPER::parse_trace_flag($name);
  }
</pre>
<p>All private flag names must be lowercase, and all private flags must be in the top 8 of the 32 bits.</p>
<p><i>The DBD::Driver::st package</i></p>
<p>This package follows the same pattern the others do:</p>

<pre>  package DBD::Driver::st;
  $DBD::Driver::st::imp_data_size = 0;
</pre>
<p>The <b>execute()</b> and <b>bind_param()</b> methods</p>
<p>This is perhaps the most difficult method because we have to consider parameter bindings here. In addition to that, there are a number of statement attributes which must be set for inherited <b>DBI</b> methods to function correctly (see &quot;Statement attributes&quot; below).</p>
<p>We present a simplified implementation by using the <i>drv_params</i> attribute from above:</p>

<pre>  sub bind_param
  {
      my ($sth, $pNum, $val, $attr) = @_;
      my $type = (ref $attr) ? $attr-&gt;{TYPE} : $attr;
      if ($type) {
          my $dbh = $sth-&gt;{Database};
          $val = $dbh-&gt;quote($sth, $type);
      }
      my $params = $sth-&gt;{drv_params};
      $params-&gt;[$pNum-1] = $val;
      1;
  }
  sub execute
  {
      my ($sth, @bind_values) = @_;
      # start of by finishing any previous execution if still active
      $sth-&gt;finish if $sth-&gt;FETCH('Active');
      my $params = (@bind_values) ?
          \@bind_values : $sth-&gt;{drv_params};
      my $numParam = $sth-&gt;FETCH('NUM_OF_PARAMS');
      return $sth-&gt;set_err($DBI::stderr, &quot;Wrong number of parameters&quot;)
          if @$params != $numParam;
      my $statement = $sth-&gt;{'Statement'};
      for (my $i = 0;  $i &lt; $numParam;  $i++) {
          $statement =~ s/?/$params-&gt;[$i]/; # XXX doesn't deal with quoting etc!
      }
      # Do anything ... we assume that an array ref of rows is
      # created and store it:
      $sth-&gt;{'drv_data'} = $data;
      $sth-&gt;{'drv_rows'} = @$data; # number of rows
      $sth-&gt;STORE('NUM_OF_FIELDS') = $numFields;
      $sth-&gt;{Active} = 1;
      @$data || '0E0';
  }
</pre>
<p>There are a number of things you should note here.</p>
<p>We initialize the <i>NUM_OF_FIELDS</i> and <i>Active</i> attributes here, because they are essential for bind_columns() to work.</p>
<p>We use attribute &quot;$sth-&gt;{Statement}&quot; which we created within prepare(). The attribute &quot;$sth-&gt;{Database}&quot;, which is nothing else than the <i>dbh</i>, was automatically created by <b>DBI</b>.</p>
<p>Finally, note that (as specified in the <b>DBI</b> specification) we return the string '0E0' instead of the number 0, so that the result tests true but equal to zero.</p>

<pre>  $sth-&gt;execute() or die $sth-&gt;errstr;
</pre>
<p>The <b>execute_array()</b>, <b>execute_for_fetch()</b> and <b>bind_param_array()</b> methods</p>
<p>In general, DBD's only need to implement execute_for_fetch() and &quot;bind_param_array&quot;. DBI's default execute_array() will invoke the DBD's execute_for_fetch() as needed.</p>
<p>The following sequence describes the interaction between DBI &quot;execute_array&quot; and a DBD's &quot;execute_for_fetch&quot;:</p>
<dl> 
<dt>1.</dt> 
<dd>App calls &quot;$sth-&gt;execute_array(\%attrs, @array_of_arrays)&quot;</dd> 
<dt>2.</dt> 
<dd>If @array_of_arrays was specified, DBI processes @array_of_arrays by calling DBD's bind_param_array(). Alternately, App may have directly called bind_param_array()</dd> 
<dt>3.</dt> 
<dd>DBD validates and binds each array</dd> 
<dt>4.</dt> 
<dd>DBI retrieves the validated param arrays from DBD's ParamArray attribute</dd> 
<dt>5.</dt> 
<dd>DBI calls DBD's &quot;execute_for_fetch($fetch_tuple_sub, \@tuple_status)&quot;, where &amp;$fetch_tuple_sub is a closure to iterate over the returned ParamArray values, and &quot;\@tuple_status&quot; is an array to receive the disposition status of each tuple.</dd> 
<dt>6.</dt> 
<dd>DBD iteratively calls &amp;$fetch_tuple_sub to retrieve parameter tuples to be added to its bulk database operation/request.</dd> 
<dt>7.</dt> 
<dd>when DBD reaches the limit of tuples it can handle in a single database operation/request, or the &amp;$fetch_tuple_sub indicates no more tuples by returning undef, the DBD executes the bulk operation, and reports the disposition of each tuple in \@tuple_status.</dd> 
<dt>8.</dt> 
<dd>DBD repeats steps 6 and 7 until all tuples are processed.</dd>
</dl>
<p>E.g., here's the essence of DBD::Oracle's execute_for_fetch:</p>

<pre>       while (1) {
           my @tuple_batch;
           for (my $i = 0; $i &lt; $batch_size; $i++) {
                push @tuple_batch, [ @{$fetch_tuple_sub-&gt;() || last} ];
           }
           last unless @tuple_batch;
           my $res = ora_execute_array($sth, \@tuple_batch,
              scalar(@tuple_batch), $tuple_batch_status);
           push @$tuple_status, @$tuple_batch_status;
       }
</pre>
<p>Note that DBI's default <b>execute_array()</b>/<b>execute_for_fetch()</b> implementation requires the use of positional (i.e., '?') placeholders. Drivers which <b>require</b> named placeholders must either emulate positional placeholders (e.g., see DBD::Oracle), or must implement their own <b>execute_array()</b>/<b>execute_for_fetch()</b> methods to properly sequence bound parameter arrays.</p>
<p>Fetching data</p>
<p>Only one method needs to be written for fetching data, fetchrow_arrayref(). The other methods, fetchrow_array(), fetchall_arrayref(), etc, as well as the database handle's &quot;select*&quot; methods are part of <b>DBI</b>, and call fetchrow_arrayref() as necessary.</p>

<pre>  sub fetchrow_arrayref
  {
      my ($sth) = @_;
      my $data = $sth-&gt;{drv_data};
      my $row = shift @$data;
      if (!$row) {
          $sth-&gt;STORE(Active =&gt; 0); # mark as no longer active
          return undef;
      }
      if ($sth-&gt;FETCH('ChopBlanks')) {
          map { $_ =~ s/\s+$//; } @$row;
      }
      return $sth-&gt;_set_fbav($row);
  }
  *fetch = \&amp;fetchrow_arrayref; # required alias for fetchrow_arrayref
</pre>
<p>Note the use of the method _set_fbav() -- this is required so that bind_col() and bind_columns() work.</p>
<p>If an error occurs which leaves the <i>$sth</i><i></i> in a state where remaining rows can't be fetched then <i>Active</i> should be turned off before the method returns.</p>
<p>The rows() method for this driver can be implemented like this:</p>

<pre>  sub rows { shift-&gt;{drv_rows} }
</pre>
<p>because it knows in advance how many rows it has fetched. Alternatively you could delete that method and so fallback to the <b>DBI</b>'s own method which does the right thing based on the number of calls to _set_fbav().</p>
<p>The more_results method</p>
<p>If your driver doesn't support multiple result sets, then don't even implement this method.</p>
<p>Otherwise, this method needs to get the statement handle ready to fetch results from the next result set, if there is one. Typically you'd start with:</p>

<pre>    $sth-&gt;finish;
</pre>
<p>then you should delete all the attributes from the attribute cache that may no longer be relevant for the new result set:</p>

<pre>    delete $sth-&gt;{$_}
        for qw(NAME TYPE PRECISION SCALE ...);
</pre>
<p>for drivers written in C use:</p>

<pre>    hv_delete((HV*)SvRV(sth), &quot;NAME&quot;, 4, G_DISCARD);
    hv_delete((HV*)SvRV(sth), &quot;NULLABLE&quot;, 8, G_DISCARD);
    hv_delete((HV*)SvRV(sth), &quot;NUM_OF_FIELDS&quot;, 13, G_DISCARD);
    hv_delete((HV*)SvRV(sth), &quot;PRECISION&quot;, 9, G_DISCARD);
    hv_delete((HV*)SvRV(sth), &quot;SCALE&quot;, 5, G_DISCARD);
    hv_delete((HV*)SvRV(sth), &quot;TYPE&quot;, 4, G_DISCARD);
</pre>
<p>Don't forget to also delete, or update, any driver-private attributes that may not be correct for the next resultset.</p>
<p>The NUM_OF_FIELDS attribute is a special case. It should be set using STORE:</p>

<pre>    $sth-&gt;STORE(NUM_OF_FIELDS =&gt; 0); /* for DBI &lt;= 1.53 */
    $sth-&gt;STORE(NUM_OF_FIELDS =&gt; $new_value);
</pre>
<p>for drivers written in C use this incantation:</p>

<pre>    /* Adjust NUM_OF_FIELDS - which also adjusts the row buffer size */
    DBIc_NUM_FIELDS(imp_sth) = 0; /* for DBI &lt;= 1.53 */
    DBIc_STATE(imp_xxh)-&gt;set_attr_k(sth, sv_2mortal(newSVpvn(&quot;NUM_OF_FIELDS&quot;,13)), 0,
        sv_2mortal(newSViv(mysql_num_fields(imp_sth-&gt;result)))
    );
</pre>
<p>For DBI versions prior to 1.54 you'll also need to explicitly adjust the number of elements in the row buffer array (DBIc_FIELDS_AV(imp_sth)) to match the new result set. Fill any new values with <b>newSV</b>(0) not &amp;sv_undef. Alternatively you could free DBIc_FIELDS_AV(imp_sth) and set it to null, but that would mean <b>bind_columns()</b> wouldn't work across result sets.</p>
<p>Statement attributes</p>
<p>The main difference between <i>dbh</i> and <i>sth</i> attributes is, that you should implement a lot of attributes here that are required by the <b>DBI</b>, such as <i>NAME</i>, <i>NULLABLE</i>, <i>TYPE</i>, etc. See &quot;Statement Handle Attributes&quot; in DBI for a complete list.</p>
<p>Pay attention to attributes which are marked as read only, such as <i>NUM_OF_PARAMS</i>. These attributes can only be set the first time a statement is executed. If a statement is prepared, then executed multiple times, warnings may be generated.</p>
<p>You can protect against these warnings, and prevent the recalculation of attributes which might be expensive to calculate (such as the <i>NAME</i> and <i>NAME_*</i> attributes):</p>

<pre>    my $storedNumParams = $sth-&gt;FETCH('NUM_OF_PARAMS');
    if (!defined $storedNumParams or $storedNumFields &lt; 0) {
        $sth-&gt;STORE('NUM_OF_PARAMS') = $numParams;
        # Set other useful attributes that only need to be set once
        # for a statement, like $sth-&gt;{NAME} and $sth-&gt;{TYPE}
    }
</pre>
<p>One particularly important attribute to set correctly (mentioned in &quot;ATTRIBUTES COMMON TO ALL HANDLES&quot; in DBI is <i>Active</i>. Many <b>DBI</b> methods, including bind_columns(), depend on this attribute.</p>
<p>Besides that the STORE() and FETCH() methods are mainly the same as above for <i>dbh</i>'s.</p>
<p>Other statement methods</p>
<p>A trivial finish() method to discard stored data, reset any attributes (such as <i>Active</i>) and do &quot;$sth-&gt;SUPER::finish()&quot;.</p>
<p>If you've defined a parse_trace_flag() method in <b>::db</b> you'll also want it in <b>::st</b>, so just alias it in:</p>

<pre>  *parse_trace_flag = \&amp;DBD::foo:db::parse_trace_flag;
</pre>
<p>And perhaps some other methods that are not part of the <b>DBI</b> specification, in particular to make metadata available. Remember that they must have names that begin with your drivers registered prefix so they can be installed using install_method().</p>
<p>If DESTROY() is called on a statement handle that's still active (&quot;$sth-&gt;{Active}&quot; is true) then it should effectively call finish().</p>

<pre>    sub DESTROY {
        my $sth = shift;
        $sth-&gt;finish if $sth-&gt;FETCH('Active');
    }
</pre> <h3>Tests</h3>
<p>The test process should conform as closely as possibly to the Perl standard test harness.</p>
<p>In particular, most (all) of the tests should be run in the <i>t</i> sub-directory, and should simply produce an &quot;ok&quot; when run under &quot;make test&quot;. For details on how this is done, see the Camel book and the section in Chapter 7, &quot;The Standard Perl Library&quot; on Test::Harness.</p>
<p>The tests may need to adapt to the type of database which is being used for testing, and to the privileges of the user testing the driver. For example, the <b>DBD::Informix</b> test code has to adapt in a number of places to the type of database to which it is connected as different Informix databases have different capabilities: some of the tests are for databases without transaction logs; others are for databases with a transaction log; some versions of the server have support for blobs, or stored procedures, or user-defined data types, and others do not.</p>
<p>When a complete file of tests must be skipped, you can provide a reason in a pseudo-comment:</p>

<pre>    if ($no_transactions_available)
    {
        print &quot;1..0 # Skip: No transactions available\n&quot;;
        exit 0;
    }
</pre>
<p>Consider downloading the <b>DBD::Informix</b> code and look at the code in <i>DBD/Informix/TestHarness.pm</i> which is used throughout the <b>DBD::Informix</b> tests in the <i>t</i> sub-directory.</p> <h2>CREATING A C/XS DRIVER</h2>
<p>Please also see the section under &quot;CREATING A PURE PERL DRIVER&quot; regarding the creation of the <i>Makefile.PL</i>.</p>
<p>Creating a new C/XS driver from scratch will always be a daunting task. You can and should greatly simplify your task by taking a good reference driver implementation and modifying that to match the database product for which you are writing a driver.</p>
<p>The de facto reference driver has been the one for <b>DBD::Oracle</b> written by Tim Bunce, who is also the author of the <b>DBI</b> package. The <b>DBD::Oracle</b> module is a good example of a driver implemented around a C-level API.</p>
<p>Nowadays it it seems better to base on <b>DBD::ODBC</b>, another driver maintained by Tim and Jeff Urlwin, because it offers a lot of metadata and seems to become the guideline for the future development. (Also as <b>DBD::Oracle</b> digs deeper into the Oracle 8 OCI interface it'll get even more hairy than it is now.)</p>
<p>The <b>DBD::Informix</b> driver is one driver implemented using embedded SQL instead of a function-based API. <b>DBD::Ingres</b> may also be worth a look.</p> <h3>C/XS version of Driver.pm</h3>
<p>A lot of the code in the <i>Driver.pm</i> file is very similar to the code for pure Perl modules - see above. However, there are also some subtle (and not so subtle) differences, including:</p>
<ul> <li>The variables <i>$DBD::Driver::</i><i>{dr|db|st}::imp_data_size</i> are not defined here, but in the XS code, because they declare the size of certain C structures.</li> <li>Some methods are typically moved to the XS code, in particular prepare(), execute(), disconnect(), disconnect_all() and the STORE() and FETCH() methods.</li> <li>Other methods are still part of <i>Driver.pm</i>, but have callbacks to the XS code.</li> <li>If the driver-specific parts of the <i>imp_drh_t</i> structure need to be formally initialized (which does not seem to be a common requirement), then you need to add a call to an appropriate XS function in the driver method of DBD::Driver::driver(), and you define the corresponding function in <i>Driver.xs</i>, and you define the C code in <i>dbdimp.c</i> and the prototype in <i>dbdimp.h</i>. <p>For example, <b>DBD::Informix</b> has such a requirement, and adds the following call after the call to _new_drh() in <i>Informix.pm</i>:</p>  <pre>  DBD::Informix::dr::driver_init($drh);
    </pre> <p>and the following code in <i>Informix.xs</i>:</p>  <pre>  # Initialize the DBD::Informix driver data structure
  void
  driver_init(drh)
      SV *drh
      CODE:
      ST(0) = dbd_ix_dr_driver_init(drh) ? &amp;sv_yes : &amp;sv_no;
    </pre> <p>and the code in <i>dbdimp.h</i> declares:</p>  <pre>  extern int dbd_ix_dr_driver_init(SV *drh);
    </pre> <p>and the code in <i>dbdimp.ec</i> (equivalent to <i>dbdimp.c</i>) defines:</p>  <pre>  /* Formally initialize the DBD::Informix driver structure */
  int
  dbd_ix_dr_driver(SV *drh)
  {
      D_imp_drh(drh);
      imp_drh-&gt;n_connections = 0;       /* No active connections */
      imp_drh-&gt;current_connection = 0;  /* No current connection */
      imp_drh-&gt;multipleconnections = (ESQLC_VERSION &gt;= 600) ? True : False;
      dbd_ix_link_newhead(&amp;imp_drh-&gt;head);  /* Empty linked list of connections */
      return 1;
  }
    </pre> <p><b>DBD::Oracle</b> has a similar requirement but gets around it by checking whether the private data part of the driver handle is all zeroed out, rather than add extra functions.</p> </li>
</ul>
<p>Now let's take a closer look at an excerpt from <i>Oracle.pm</i> (revised heavily to remove idiosyncrasies) as an example, ignoring things that were already discussed for pure Perl drivers.</p>
<p><i>The connect method</i></p>
<p>The connect method is the database handle constructor. You could write either of two versions of this method: either one which takes connection attributes (new code) and one which ignores them (old code only).</p>
<p>If you ignore the connection attributes, then you omit all mention of the <i>$auth</i><i></i> variable (which is a reference to a hash of attributes), and the XS system manages the differences for you.</p>

<pre>  sub connect
  {
      my ($drh, $dbname, $user, $auth, $attr) = @_;
      # Some database specific verifications, default settings
      # and the like following here. This should only include
      # syntax checks or similar stuff where it's legal to
      # 'die' in case of errors.
      my $dbh = DBI::_new_dbh($drh, {
              'Name'   =&gt; $dbname,
          })
          or return undef;
      # Call the driver-specific function _login in Driver.xs file which
      # calls the DBMS-specific function(s) to connect to the database,
      # and populate internal handle data.
      DBD::Driver::db::_login($dbh, $dbname, $user, $auth, $attr)
          or return undef;
      $dbh;
  }
</pre>
<p>This is mostly the same as in the pure Perl case, the exception being the use of the private _login() callback, which is the function that will really connect to the database. It is implemented in <i>Driver.xst</i> (you should not implement it) and calls dbd_db_login6() or &quot;dbd_db_login6_sv&quot; from <i>dbdimp.c</i>. See below for details.</p>
<p>If your driver has driver-specific attributes which may be passed in the connect method and hence end up in $attr in &quot;dbd_db_login6&quot; then it is best to delete any you process so DBI does not send them again via STORE after connect. You can do this in C like this:</p>

<pre>  DBD_ATTRIB_DELETE(attr, &quot;my_attribute_name&quot;,
                    strlen(&quot;my_attribute_name&quot;));
</pre>
<p>However, prior to DBI subversion version 11605 (and fixed post 1.607) DBD_ATTRIB_DELETE segfaulted so if you cannot guarantee the DBI version will be post 1.607 you need to use:</p>

<pre>  hv_delete((HV*)SvRV(attr), &quot;my_attribute_name&quot;,
                     strlen(&quot;my_attribute_name&quot;), G_DISCARD);
 *FIX ME* Discuss removing attributes in Perl code.
</pre>
<p><i>The disconnect_all method</i></p>

<pre> *FIX ME* T.B.S
</pre>
<p><i>The data_sources method</i></p>
<p>If your data_sources() method can be implemented in pure Perl, then do so because it is easier than doing it in XS code (see the section above for pure Perl drivers).</p>
<p>If your data_sources() method must call onto compiled functions, then you will need to define <i>dbd_dr_data_sources</i> in your <i>dbdimp.h</i> file, which will trigger <i>Driver.xst</i> (in <b>DBI</b> v1.33 or greater) to generate the XS code that calls your actual C function (see the discussion below for details) and you do not code anything in <i>Driver.pm</i> to handle it.</p>
<p><i>The prepare method</i></p>
<p>The prepare method is the statement handle constructor, and most of it is not new. Like the connect() method, it now has a C callback:</p>

<pre>  package DBD::Driver::db; # ====== DATABASE ======
  use strict;
  sub prepare
  {
      my ($dbh, $statement, $attribs) = @_;
      # create a 'blank' sth
      my $sth = DBI::_new_sth($dbh, {
          'Statement' =&gt; $statement,
          })
          or return undef;
      # Call the driver-specific function _prepare in Driver.xs file
      # which calls the DBMS-specific function(s) to prepare a statement
      # and populate internal handle data.
      DBD::Driver::st::_prepare($sth, $statement, $attribs)
          or return undef;
      $sth;
  }
</pre>
<p><i>The execute method</i></p>

<pre> *FIX ME* T.B.S
</pre>
<p><i>The fetchrow_arrayref method</i></p>

<pre> *FIX ME* T.B.S
</pre>
<p><i>Other methods?</i></p>

<pre> *FIX ME* T.B.S
</pre> <h3>Driver.xs</h3>
<p><i>Driver.xs</i> should look something like this:</p>

<pre>  #include &quot;Driver.h&quot;
  DBISTATE_DECLARE;
  INCLUDE: Driver.xsi
  MODULE = DBD::Driver    PACKAGE = DBD::Driver::dr
  /* Non-standard drh XS methods following here, if any.       */
  /* If none (the usual case), omit the MODULE line above too. */
  MODULE = DBD::Driver    PACKAGE = DBD::Driver::db
  /* Non-standard dbh XS methods following here, if any.       */
  /* Currently this includes things like _list_tables from     */
  /* DBD::mSQL and DBD::mysql.                                 */
  MODULE = DBD::Driver    PACKAGE = DBD::Driver::st
  /* Non-standard sth XS methods following here, if any.       */
  /* In particular this includes things like _list_fields from */
  /* DBD::mSQL and DBD::mysql for accessing metadata.          */
</pre>
<p>Note especially the include of <i>Driver.xsi</i> here: <b>DBI</b> inserts stub functions for almost all private methods here which will typically do much work for you.</p>
<p>Wherever you really have to implement something, it will call a private function in <i>dbdimp.c</i>, and this is what you have to implement.</p>
<p>You need to set up an extra routine if your driver needs to export constants of its own, analogous to the SQL types available when you say:</p>

<pre>  use DBI qw(:sql_types);
 *FIX ME* T.B.S
</pre> <h3>Driver.h</h3>
<p><i>Driver.h</i> is very simple and the operational contents should look like this:</p>

<pre>  #ifndef DRIVER_H_INCLUDED
  #define DRIVER_H_INCLUDED
  #define NEED_DBIXS_VERSION 93    /* 93 for DBI versions 1.00 to 1.51+ */
  #define PERL_NO_GET_CONTEXT      /* if used require DBI 1.51+ */
  #include &lt;DBIXS.h&gt;      /* installed by the DBI module  */
  #include &quot;dbdimp.h&quot;
  #include &quot;dbivport.h&quot;   /* see below                    */
  #include &lt;dbd_xsh.h&gt;    /* installed by the DBI module  */
  #endif /* DRIVER_H_INCLUDED */
</pre>
<p>The <i>DBIXS.h</i> header defines most of the interesting information that the writer of a driver needs.</p>
<p>The file <i>dbd_xsh.h</i> header provides prototype declarations for the C functions that you might decide to implement. Note that you should normally only define one of dbd_db_login(), dbd_db_login6() or &quot;dbd_db_login6_sv&quot; unless you are intent on supporting really old versions of <b>DBI</b> (prior to <b>DBI</b> 1.06) as well as modern versions. The only standard, <b>DBI</b>-mandated functions that you need write are those specified in the <i>dbd_xsh.h</i> header. You might also add extra driver-specific functions in <i>Driver.xs</i>.</p>
<p>The <i>dbivport.h</i> file should be <i>copied</i> from the latest <b>DBI</b> release into your distribution each time you modify your driver. Its job is to allow you to enhance your code to work with the latest <b>DBI</b> API while still allowing your driver to be compiled and used with older versions of the <b>DBI</b> (for example, when the DBIh_SET_ERR_CHAR() macro was added to <b>DBI</b> 1.41, an emulation of it was added to <i>dbivport.h</i>). This makes users happy and your life easier. Always read the notes in <i>dbivport.h</i> to check for any limitations in the emulation that you should be aware of.</p>
<p>With <b>DBI</b> v1.51 or better I recommend that the driver defines <i>PERL_NO_GET_CONTEXT</i> before <i>DBIXS.h</i> is included. This can significantly improve efficiency when running under a thread enabled perl. (Remember that the standard perl in most Linux distributions is built with threads enabled. So is ActiveState perl for Windows, and perl built for Apache mod_perl2.) If you do this there are some things to keep in mind:</p>
<ul> <li>If <i>PERL_NO_GET_CONTEXT</i> is defined, then every function that calls the Perl API will need to start out with a &quot;dTHX;&quot; declaration.</li> <li>You'll know which functions need this, because the C compiler will complain that the undeclared identifier &quot;my_perl&quot; is used if <i>and only if</i> the perl you are using to develop and test your driver has threads enabled.</li> <li>If you don't remember to test with a thread-enabled perl before making a release it's likely that you'll get failure reports from users who are.</li> <li>For driver private functions it is possible to gain even more efficiency by replacing &quot;dTHX;&quot; with &quot;pTHX_&quot; prepended to the parameter list and then &quot;aTHX_&quot; prepended to the argument list where the function is called.</li>
</ul>
<p>See &quot;How multiple interpreters and concurrency are supported&quot; in perlguts for additional information about <i>PERL_NO_GET_CONTEXT</i>.</p> <h3>Implementation header dbdimp.h</h3>
<p>This header file has two jobs:</p>
<p>First it defines data structures for your private part of the handles. Note that the DBI provides many common fields for you. For example the statement handle (imp_sth) already has a row_count field with an IV type that accessed via the DBIc_ROW_COUNT(imp_sth) macro. Using this is strongly recommended as it's built in to some DBI internals so the DBI can 'just work' in more cases and you'll have less driver-specific code to write. Study DBIXS.h to see what's included with each type of handle.</p>
<p>Second it defines macros that rename the generic names like dbd_db_login() to database specific names like ora_db_login(). This avoids name clashes and enables use of different drivers when you work with a statically linked perl.</p>
<p>It also will have the important task of disabling XS methods that you don't want to implement.</p>
<p>Finally, the macros will also be used to select alternate implementations of some functions. For example, the dbd_db_login() function is not passed the attribute hash.</p>
<p>Since <b>DBI</b> v1.06, if a dbd_db_login6() macro is defined (for a function with 6 arguments), it will be used instead with the attribute hash passed as the sixth argument.</p>
<p>Since <b>DBI</b> post v1.607, if a dbd_db_login6_sv() macro is defined (for a function like dbd_db_login6 but with scalar pointers for the dbname, username and password), it will be used instead. This will allow your login6 function to see if there are any Unicode characters in the dbname.</p>
<p>Similarly defining dbd_db_do4_iv is preferred over dbd_db_do4, dbd_st_rows_iv over dbd_st_rows, and dbd_st_execute_iv over dbd_st_execute. The *_iv forms are declared to return the IV type instead of an int.</p>
<p>People used to just pick Oracle's <i>dbdimp.c</i> and use the same names, structures and types. I strongly recommend against that. At first glance this saves time, but your implementation will be less readable. It was just hell when I had to separate <b>DBI</b> specific parts, Oracle specific parts, mSQL specific parts and mysql specific parts in <b>DBD::mysql</b>'s <i>dbdimp.h</i> and <i>dbdimp.c</i>. (<b>DBD::mysql</b> was a port of <b>DBD::mSQL</b> which was based on <b>DBD::Oracle</b>.) [Seconded, based on the experience taking <b>DBD::Informix</b> apart, even though the version inherited in 1996 was only based on <b>DBD::Oracle</b>.]</p>
<p>This part of the driver is <i>your exclusive part</i>. Rewrite it from scratch, so it will be clean and short: in other words, a better piece of code. (Of course keep an eye on other people's work.)</p>

<pre>  struct imp_drh_st {
      dbih_drc_t com;           /* MUST be first element in structure   */
      /* Insert your driver handle attributes here */
  };
  struct imp_dbh_st {
      dbih_dbc_t com;           /* MUST be first element in structure   */
      /* Insert your database handle attributes here */
  };
  struct imp_sth_st {
      dbih_stc_t com;           /* MUST be first element in structure   */
      /* Insert your statement handle attributes here */
  };
  /*  Rename functions for avoiding name clashes; prototypes are  */
  /*  in dbd_xsh.h                                                */
  #define dbd_init            drv_dr_init
  #define dbd_db_login6_sv    drv_db_login_sv
  #define dbd_db_do           drv_db_do
  ... many more here ...
</pre>
<p>These structures implement your private part of the handles.</p>
<p>You <i>have</i> to use the name &quot;imp_dbh_{dr|db|st}&quot; and the first field <i>must</i> be of type <i>dbih_drc_t|_dbc_t|_stc_t</i> and <i>must</i> be called &quot;com&quot;.</p>
<p>You should never access these fields directly, except by using the <b><i>DBIc_xxx()</i></b><i></i> macros below.</p> <h3>Implementation source dbdimp.c</h3>
<p>Conventionally, <i>dbdimp.c</i> is the main implementation file (but <b>DBD::Informix</b> calls the file <i>dbdimp.ec</i>). This section includes a short note on each function that is used in the <i>Driver.xsi</i> template and thus <i>has</i> to be implemented.</p>
<p>Of course, you will probably also need to implement other support functions, which should usually be file static if they are placed in <i>dbdimp.c</i>. If they are placed in other files, you need to list those files in <i>Makefile.PL</i> (and <i>MANIFEST</i>) to handle them correctly.</p>
<p>It is wise to adhere to a namespace convention for your functions to avoid conflicts. For example, for a driver with prefix <i>drv_</i>, you might call externally visible functions <i>dbd_drv_xxxx</i>. You should also avoid non-constant global variables as much as possible to improve the support for threading.</p>
<p>Since Perl requires support for function prototypes (ANSI or ISO or Standard C), you should write your code using function prototypes too.</p>
<p>It is possible to use either the unmapped names such as dbd_init() or the mapped names such as dbd_ix_dr_init() in the <i>dbdimp.c</i> file. <b>DBD::Informix</b> uses the mapped names which makes it easier to identify where to look for linkage problems at runtime (which will report errors using the mapped names).</p>
<p>Most other drivers, and in particular <b>DBD::Oracle</b>, use the unmapped names in the source code which makes it a little easier to compare code between drivers and eases discussions on the <i>dbi-dev</i> mailing list. The majority of the code fragments here will use the unmapped names.</p>
<p>Ultimately, you should provide implementations for most of the functions listed in the <i>dbd_xsh.h</i> header. The exceptions are optional functions (such as dbd_st_rows()) and those functions with alternative signatures, such as &quot;dbd_db_login6_sv&quot;, dbd_db_login6() and <b><i>dbd_db_login()</i></b><i></i>. Then you should only implement one of the alternatives, and generally the newer one of the alternatives.</p>
<p><i>The dbd_init method</i></p>

<pre>  #include &quot;Driver.h&quot;
  DBISTATE_DECLARE;
  void dbd_init(dbistate_t* dbistate)
  {
      DBISTATE_INIT;  /*  Initialize the DBI macros  */
  }
</pre>
<p>The dbd_init() function will be called when your driver is first loaded; the bootstrap command in DBD::Driver::dr::driver() triggers this, and the call is generated in the <i>BOOT</i> section of <i>Driver.xst</i>. These statements are needed to allow your driver to use the <b>DBI</b> macros. They will include your private header file <i>dbdimp.h</i> in turn. Note that <i>DBISTATE_INIT</i> requires the name of the argument to dbd_init() to be called dbistate().</p>
<p><i>The dbd_drv_error method</i></p>
<p>You need a function to record errors so <b>DBI</b> can access them properly. You can call it whatever you like, but we'll call it dbd_drv_error() here.</p>
<p>The argument list depends on your database software; different systems provide different ways to get at error information.</p>

<pre>  static void dbd_drv_error(SV *h, int rc, const char *what)
  {
</pre>
<p>Note that <i>h</i> is a generic handle, may it be a driver handle, a database or a statement handle.</p>

<pre>      D_imp_xxh(h);
</pre>
<p>This macro will declare and initialize a variable <i>imp_xxh</i> with a pointer to your private handle pointer. You may cast this to to <i>imp_drh_t</i>, <i>imp_dbh_t</i> or <i>imp_sth_t</i>.</p>
<p>To record the error correctly, equivalent to the set_err() method, use one of the DBIh_SET_ERR_CHAR(...) or DBIh_SET_ERR_SV(...) macros, which were added in <b>DBI</b> 1.41:</p>

<pre>  DBIh_SET_ERR_SV(h, imp_xxh, err, errstr, state, method);
  DBIh_SET_ERR_CHAR(h, imp_xxh, err_c, err_i, errstr, state, method);
</pre>
<p>For &quot;DBIh_SET_ERR_SV&quot; the <i>err</i>, <i>errstr</i>, <i>state</i>, and <i>method</i> parameters are &quot;SV*&quot; (use &amp;sv_undef instead of NULL).</p>
<p>For &quot;DBIh_SET_ERR_CHAR&quot; the <i>err_c</i>, <i>errstr</i>, <i>state</i>, <i>method</i> parameters are &quot;char*&quot;.</p>
<p>The <i>err_i</i> parameter is an &quot;IV&quot; that's used instead of <i>err_c</i> if <i>err_c</i> is &quot;Null&quot;.</p>
<p>The <i>method</i> parameter can be ignored.</p>
<p>The &quot;DBIh_SET_ERR_CHAR&quot; macro is usually the simplest to use when you just have an integer error code and an error message string:</p>

<pre>  DBIh_SET_ERR_CHAR(h, imp_xxh, Nullch, rc, what, Nullch, Nullch);
</pre>
<p>As you can see, any parameters that aren't relevant to you can be &quot;Null&quot;.</p>
<p>To make drivers compatible with <b>DBI</b> &lt; 1.41 you should be using <i>dbivport.h</i> as described in &quot;Driver.h&quot; above.</p>
<p>The (obsolete) macros such as &quot;DBIh_EVENT2&quot; should be removed from drivers.</p>
<p>The names &quot;dbis&quot; and &quot;DBIS&quot;, which were used in previous versions of this document, should be replaced with the DBIc_DBISTATE(imp_xxh) macro.</p>
<p>The name &quot;DBILOGFP&quot;, which was also used in previous versions of this document, should be replaced by DBIc_LOGPIO(imp_xxh).</p>
<p>Your code should not call the C &quot;&lt;stdio.h&gt;&quot; I/O functions; you should use PerlIO_printf() as shown:</p>

<pre>      if (DBIc_TRACE_LEVEL(imp_xxh) &gt;= 2)
          PerlIO_printf(DBIc_LOGPIO(imp_xxh), &quot;foobar %s: %s\n&quot;,
              foo, neatsvpv(errstr,0));
</pre>
<p>That's the first time we see how tracing works within a <b>DBI</b> driver. Make use of this as often as you can, but don't output anything at a trace level less than 3. Levels 1 and 2 are reserved for the <b>DBI</b>.</p>
<p>You can define up to 8 private trace flags using the top 8 bits of DBIc_TRACE_FLAGS(imp), that is: 0xFF000000. See the parse_trace_flag() method elsewhere in this document.</p>
<p><i>The dbd_dr_data_sources method</i></p>
<p>This method is optional; the support for it was added in <b>DBI</b> v1.33.</p>
<p>As noted in the discussion of <i>Driver.pm</i>, if the data sources can be determined by pure Perl code, do it that way. If, as in <b>DBD::Informix</b>, the information is obtained by a C function call, then you need to define a function that matches the prototype:</p>

<pre>  extern AV *dbd_dr_data_sources(SV *drh, imp_drh_t *imp_drh, SV *attrs);
</pre>
<p>An outline implementation for <b>DBD::Informix</b> follows, assuming that the sqgetdbs() function call shown will return up to 100 databases names, with the pointers to each name in the array dbsname and the name strings themselves being stores in dbsarea.</p>

<pre>  AV *dbd_dr_data_sources(SV *drh, imp_drh_t *imp_drh, SV *attr)
  {
      int ndbs;
      int i;
      char *dbsname[100];
      char  dbsarea[10000];
      AV *av = Nullav;
      if (sqgetdbs(&amp;ndbs, dbsname, 100, dbsarea, sizeof(dbsarea)) == 0)
      {
          av = NewAV();
          av_extend(av, (I32)ndbs);
          sv_2mortal((SV *)av);
          for (i = 0; i &lt; ndbs; i++)
            av_store(av, i, newSVpvf(&quot;dbi:Informix:%s&quot;, dbsname[i]));
      }
      return(av);
  }
</pre>
<p>The actual <b>DBD::Informix</b> implementation has a number of extra lines of code, logs function entry and exit, reports the error from sqgetdbs(), and uses &quot;#define&quot;'d constants for the array sizes.</p>
<p><i>The dbd_db_login6 method</i></p>

<pre>  int dbd_db_login6_sv(SV* dbh, imp_dbh_t* imp_dbh, SV* dbname,
                       SV* user, SV* auth, SV *attr);
  or
  int dbd_db_login6(SV* dbh, imp_dbh_t* imp_dbh, char* dbname,
                   char* user, char* auth, SV *attr);
</pre>
<p>This function will really connect to the database. The argument <i>dbh</i> is the database handle. <i>imp_dbh</i> is the pointer to the handles private data, as is <i>imp_xxx</i> in dbd_drv_error() above. The arguments <i>dbname</i>, <i>user</i>, <i>auth</i> and <i>attr</i> correspond to the arguments of the driver handle's connect() method.</p>
<p>You will quite often use database specific attributes here, that are specified in the DSN. I recommend you parse the DSN (using Perl) within the connect() method and pass the segments of the DSN via the attributes parameter through _login() to dbd_db_login6().</p>
<p>Here's how you fetch them; as an example we use <i>hostname</i> attribute, which can be up to 12 characters long excluding null terminator:</p>

<pre>  SV** svp;
  STRLEN len;
  char* hostname;
  if ( (svp = DBD_ATTRIB_GET_SVP(attr, &quot;drv_hostname&quot;, 12)) &amp;&amp; SvTRUE(*svp)) {
      hostname = SvPV(*svp, len);
      DBD_ATTRIB_DELETE(attr, &quot;drv_hostname&quot;, 12); /* avoid later STORE */
  } else {
      hostname = &quot;localhost&quot;;
  }
</pre>
<p>If you handle any driver specific attributes in the dbd_db_login6 method you probably want to delete them from &quot;attr&quot; (as above with DBD_ATTRIB_DELETE). If you don't delete your handled attributes DBI will call &quot;STORE&quot; for each attribute after the connect/login and this is at best redundant for attributes you have already processed.</p>
<p><b>Note: Until revision 11605 (post DBI 1.607), there was a problem with</b> <b>DBD_ATTRIBUTE_DELETE so unless you require a DBI version after 1.607</b> <b>you need to replace each DBD_ATTRIBUTE_DELETE call with:</b></p>

<pre>  hv_delete((HV*)SvRV(attr), key, key_len, G_DISCARD)
</pre>
<p>Note that you can also obtain standard attributes such as <i>AutoCommit</i> and <i>ChopBlanks</i> from the attributes parameter, using &quot;DBD_ATTRIB_GET_IV&quot; for integer attributes.</p>
<p>If, for example, your database does not support transactions but <i>AutoCommit</i> is set off (requesting transaction support), then you can emulate a 'failure to connect'.</p>
<p>Now you should really connect to the database. In general, if the connection fails, it is best to ensure that all allocated resources are released so that the handle does not need to be destroyed separately. If you are successful (and possibly even if you fail but you have allocated some resources), you should use the following macros:</p>

<pre>  DBIc_IMPSET_on(imp_dbh);
</pre>
<p>This indicates that the driver (implementor) has allocated resources in the <i>imp_dbh</i> structure and that the implementors private dbd_db_destroy() function should be called when the handle is destroyed.</p>

<pre>  DBIc_ACTIVE_on(imp_dbh);
</pre>
<p>This indicates that the handle has an active connection to the server and that the dbd_db_disconnect() function should be called before the handle is destroyed.</p>
<p>Note that if you do need to fail, you should report errors via the <i>drh</i> or <i>imp_drh</i> rather than via <i>dbh</i> or <i>imp_dbh</i> because <i>imp_dbh</i> will be destroyed by the failure, so errors recorded in that handle will not be visible to <b>DBI</b>, and hence not the user either.</p>
<p>Note too, that the function is passed <i>dbh</i> and <i>imp_dbh</i>, and there is a macro &quot;D_imp_drh_from_dbh&quot; which can recover the <i>imp_drh</i> from the <i>imp_dbh</i>. However, there is no <b>DBI</b> macro to provide you with the <i>drh</i> given either the <i>imp_dbh</i> or the <i>dbh</i> or the <i>imp_drh</i> (and there's no way to recover the <i>dbh</i> given just the <i>imp_dbh</i>).</p>
<p>This suggests that, despite the above notes about dbd_drv_error() taking an &quot;SV *&quot;, it may be better to have two error routines, one taking <i>imp_dbh</i> and one taking <i>imp_drh</i> instead. With care, you can factor most of the formatting code out so that these are small routines calling a common error formatter. See the code in <b>DBD::Informix</b> 1.05.00 for more information.</p>
<p>The dbd_db_login6() function should return <i>TRUE</i> for success, <i>FALSE</i> otherwise.</p>
<p>Drivers implemented long ago may define the five-argument function dbd_db_login() instead of dbd_db_login6(). The missing argument is the attributes. There are ways to work around the missing attributes, but they are ungainly; it is much better to use the 6-argument form. Even later drivers will use dbd_db_login6_sv() which provides the dbname, username and password as SVs.</p>
<p><i>The dbd_db_commit and dbd_db_rollback methods</i></p>

<pre>  int dbd_db_commit(SV *dbh, imp_dbh_t *imp_dbh);
  int dbd_db_rollback(SV* dbh, imp_dbh_t* imp_dbh);
</pre>
<p>These are used for commit and rollback. They should return <i>TRUE</i> for success, <i>FALSE</i> for error.</p>
<p>The arguments <i>dbh</i> and <i>imp_dbh</i> are the same as for dbd_db_login6() above; I will omit describing them in what follows, as they appear always.</p>
<p>These functions should return <i>TRUE</i> for success, <i>FALSE</i> otherwise.</p>
<p><i>The dbd_db_disconnect method</i></p>
<p>This is your private part of the disconnect() method. Any <i>dbh</i> with the <i>ACTIVE</i> flag on must be disconnected. (Note that you have to set it in dbd_db_connect() above.)</p>

<pre>  int dbd_db_disconnect(SV* dbh, imp_dbh_t* imp_dbh);
</pre>
<p>The database handle will return <i>TRUE</i> for success, <i>FALSE</i> otherwise. In any case it should do a:</p>

<pre>  DBIc_ACTIVE_off(imp_dbh);
</pre>
<p>before returning so <b>DBI</b> knows that dbd_db_disconnect() was executed.</p>
<p>Note that there's nothing to stop a <i>dbh</i> being <i>disconnected</i> while it still have active children. If your database API reacts badly to trying to use an <i>sth</i> in this situation then you'll need to add code like this to all <i>sth</i> methods:</p>

<pre>  if (!DBIc_ACTIVE(DBIc_PARENT_COM(imp_sth)))
    return 0;
</pre>
<p>Alternatively, you can add code to your driver to keep explicit track of the statement handles that exist for each database handle and arrange to destroy those handles before disconnecting from the database. There is code to do this in <b>DBD::Informix</b>. Similar comments apply to the driver handle keeping track of all the database handles.</p>
<p>Note that the code which destroys the subordinate handles should only release the associated database resources and mark the handles inactive; it does not attempt to free the actual handle structures.</p>
<p>This function should return <i>TRUE</i> for success, <i>FALSE</i> otherwise, but it is not clear what anything can do about a failure.</p>
<p><i>The dbd_db_discon_all method</i></p>

<pre>  int dbd_discon_all (SV *drh, imp_drh_t *imp_drh);
</pre>
<p>This function may be called at shutdown time. It should make best-efforts to disconnect all database handles - if possible. Some databases don't support that, in which case you can do nothing but return 'success'.</p>
<p>This function should return <i>TRUE</i> for success, <i>FALSE</i> otherwise, but it is not clear what anything can do about a failure.</p>
<p><i>The dbd_db_destroy method</i></p>
<p>This is your private part of the database handle destructor. Any <i>dbh</i> with the <i>IMPSET</i> flag on must be destroyed, so that you can safely free resources. (Note that you have to set it in dbd_db_connect() above.)</p>

<pre>  void dbd_db_destroy(SV* dbh, imp_dbh_t* imp_dbh)
  {
      DBIc_IMPSET_off(imp_dbh);
  }
</pre>
<p>The <b>DBI</b> <i>Driver.xst</i> code will have called dbd_db_disconnect() for you, if the handle is still 'active', before calling dbd_db_destroy().</p>
<p>Before returning the function must switch <i>IMPSET</i> to off, so <b>DBI</b> knows that the destructor was called.</p>
<p>A <b>DBI</b> handle doesn't keep references to its children. But children do keep references to their parents. So a database handle won't be &quot;DESTROY&quot;'d until all its children have been &quot;DESTROY&quot;'d.</p>
<p><i>The dbd_db_STORE_attrib method</i></p>
<p>This function handles</p>

<pre>  $dbh-&gt;{$key} = $value;
</pre>
<p>Its prototype is:</p>

<pre>  int dbd_db_STORE_attrib(SV* dbh, imp_dbh_t* imp_dbh, SV* keysv,
                          SV* valuesv);
</pre>
<p>You do not handle all attributes; on the contrary, you should not handle <b>DBI</b> attributes here: leave this to <b>DBI</b>. (There are two exceptions, <i>AutoCommit</i> and <i>ChopBlanks</i>, which you should care about.)</p>
<p>The return value is <i>TRUE</i> if you have handled the attribute or <i>FALSE</i> otherwise. If you are handling an attribute and something fails, you should call dbd_drv_error(), so <b>DBI</b> can raise exceptions, if desired. If dbd_drv_error() returns, however, you have a problem: the user will never know about the error, because he typically will not check &quot;$dbh-&gt;errstr()&quot;.</p>
<p>I cannot recommend a general way of going on, if dbd_drv_error() returns, but there are examples where even the <b>DBI</b> specification expects that you croak(). (See the <i>AutoCommit</i> method in DBI.)</p>
<p>If you have to store attributes, you should either use your private data structure <i>imp_xxx</i>, the handle hash (via &quot;(HV*)SvRV(dbh)&quot;), or use the private <i>imp_data</i>.</p>
<p>The first is best for internal C values like integers or pointers and where speed is important within the driver. The handle hash is best for values the user may want to get/set via driver-specific attributes. The private <i>imp_data</i> is an additional &quot;SV&quot; attached to the handle. You could think of it as an unnamed handle attribute. It's not normally used.</p>
<p><i>The dbd_db_FETCH_attrib method</i></p>
<p>This is the counterpart of dbd_db_STORE_attrib(), needed for:</p>

<pre>  $value = $dbh-&gt;{$key};
</pre>
<p>Its prototype is:</p>

<pre>  SV* dbd_db_FETCH_attrib(SV* dbh, imp_dbh_t* imp_dbh, SV* keysv);
</pre>
<p>Unlike all previous methods this returns an &quot;SV&quot; with the value. Note that you should normally execute sv_2mortal(), if you return a nonconstant value. (Constant values are &amp;sv_undef, &amp;sv_no and &amp;sv_yes.)</p>
<p>Note, that <b>DBI</b> implements a caching algorithm for attribute values. If you think, that an attribute may be fetched, you store it in the <i>dbh</i> itself:</p>

<pre>  if (cacheit) /* cache value for later DBI 'quick' fetch? */
      hv_store((HV*)SvRV(dbh), key, kl, cachesv, 0);
</pre>
<p><i>The dbd_st_prepare method</i></p>
<p>This is the private part of the prepare() method. Note that you <b>must not</b> really execute the statement here. You may, however, preparse and validate the statement, or do similar things.</p>

<pre>  int dbd_st_prepare(SV* sth, imp_sth_t* imp_sth, char* statement,
                     SV* attribs);
</pre>
<p>A typical, simple, possibility is to do nothing and rely on the perl prepare() code that set the <i>Statement</i> attribute on the handle. This attribute can then be used by dbd_st_execute().</p>
<p>If the driver supports placeholders then the <i>NUM_OF_PARAMS</i> attribute must be set correctly by dbd_st_prepare():</p>

<pre>  DBIc_NUM_PARAMS(imp_sth) = ...
</pre>
<p>If you can, you should also setup attributes like <i>NUM_OF_FIELDS</i>, <i>NAME</i>, etc. here, but <b>DBI</b> doesn't require that - they can be deferred until <b>execute()</b> is called. However, if you do, document it.</p>
<p>In any case you should set the <i>IMPSET</i> flag, as you did in dbd_db_connect() above:</p>

<pre>  DBIc_IMPSET_on(imp_sth);
</pre>
<p><i>The dbd_st_execute method</i></p>
<p>This is where a statement will really be executed.</p>

<pre>  int dbd_st_execute(SV* sth, imp_sth_t* imp_sth);
</pre>
<p>&quot;dbd_st_execute&quot; should return -2 for any error, -1 if the number of rows affected is unknown else it should be the number of affected (updated, inserted) rows.</p>
<p>Note that you must be aware a statement may be executed repeatedly. Also, you should not expect that finish() will be called between two executions, so you might need code, like the following, near the start of the function:</p>

<pre>  if (DBIc_ACTIVE(imp_sth))
      dbd_st_finish(h, imp_sth);
</pre>
<p>If your driver supports the binding of parameters (it should!), but the database doesn't, you must do it here. This can be done as follows:</p>

<pre>  SV *svp;
  char* statement = DBD_ATTRIB_GET_PV(h, &quot;Statement&quot;, 9, svp, &quot;&quot;);
  int numParam = DBIc_NUM_PARAMS(imp_sth);
  int i;
  for (i = 0; i &lt; numParam; i++)
  {
      char* value = dbd_db_get_param(sth, imp_sth, i);
      /* It is your drivers task to implement dbd_db_get_param,    */
      /* it must be setup as a counterpart of dbd_bind_ph.         */
      /* Look for '?' and replace it with 'value'.  Difficult      */
      /* task, note that you may have question marks inside        */
      /* quotes and comments the like ...  :-(                     */
      /* See DBD::mysql for an example. (Don't look too deep into  */
      /* the example, you will notice where I was lazy ...)        */
  }
</pre>
<p>The next thing is to really execute the statement.</p>
<p>Note that you must set the attributes <i>NUM_OF_FIELDS</i>, <i>NAME</i>, etc when the statement is successfully executed if the driver has not already done so: they may be used even before a potential fetchrow(). In particular you have to tell <b>DBI</b> the number of fields that the statement has, because it will be used by <b>DBI</b> internally. Thus the function will typically ends with:</p>

<pre>  if (isSelectStatement) {
      DBIc_NUM_FIELDS(imp_sth) = numFields;
      DBIc_ACTIVE_on(imp_sth);
  }
</pre>
<p>It is important that the <i>ACTIVE</i> flag only be set for &quot;SELECT&quot; statements (or any other statements that can return many values from the database using a cursor-like mechanism). See dbd_db_connect() above for more explanations.</p>
<p>There plans for a preparse function to be provided by <b>DBI</b>, but this has not reached fruition yet. Meantime, if you want to know how ugly it can get, try looking at the dbd_ix_preparse() in <b>DBD::Informix</b> <i>dbdimp.ec</i> and the related functions in <i>iustoken.c</i> and <i>sqltoken.c</i>.</p>
<p><i>The dbd_st_fetch method</i></p>
<p>This function fetches a row of data. The row is stored in in an array, of &quot;SV&quot;'s that <b>DBI</b> prepares for you. This has two advantages: it is fast (you even reuse the &quot;SV&quot;'s, so they don't have to be created after the first fetchrow()), and it guarantees that <b>DBI</b> handles bind_cols() for you.</p>
<p>What you do is the following:</p>

<pre>  AV* av;
  int numFields = DBIc_NUM_FIELDS(imp_sth); /* Correct, if NUM_FIELDS
      is constant for this statement. There are drivers where this is
      not the case! */
  int chopBlanks = DBIc_is(imp_sth, DBIcf_ChopBlanks);
  int i;
  if (!fetch_new_row_of_data(...)) {
      ... /* check for error or end-of-data */
      DBIc_ACTIVE_off(imp_sth); /* turn off Active flag automatically */
      return Nullav;
  }
  /* get the fbav (field buffer array value) for this row       */
  /* it is very important to only call this after you know      */
  /* that you have a row of data to return.                     */
  av = DBIc_DBISTATE(imp_sth)-&gt;get_fbav(imp_sth);
  for (i = 0; i &lt; numFields; i++) {
      SV* sv = fetch_a_field(..., i);
      if (chopBlanks &amp;&amp; SvOK(sv) &amp;&amp; type_is_blank_padded(field_type[i])) {
          /*  Remove white space from end (only) of sv  */
      }
      sv_setsv(AvARRAY(av)[i], sv); /* Note: (re)use! */
  }
  return av;
</pre>
<p>There's no need to use a fetch_a_field() function returning an &quot;SV*&quot;. It's more common to use your database API functions to fetch the data as character strings and use code like this:</p>

<pre>  sv_setpvn(AvARRAY(av)[i], char_ptr, char_count);
</pre>
<p>&quot;NULL&quot; values must be returned as &quot;undef&quot;. You can use code like this:</p>

<pre>  SvOK_off(AvARRAY(av)[i]);
</pre>
<p>The function returns the &quot;AV&quot; prepared by <b>DBI</b> for success or &quot;Nullav&quot; otherwise.</p>

<pre> *FIX ME* Discuss what happens when there's no more data to fetch.
 Are errors permitted if another fetch occurs after the first fetch
 that reports no more data. (Permitted, not required.)
</pre>
<p>If an error occurs which leaves the <i>$sth</i><i></i> in a state where remaining rows can't be fetched then <i>Active</i> should be turned off before the method returns.</p>
<p><i>The dbd_st_finish3 method</i></p>
<p>The &quot;$sth-&gt;finish()&quot; method can be called if the user wishes to indicate that no more rows will be fetched even if the database has more rows to offer, and the <b>DBI</b> code can call the function when handles are being destroyed. See the <b>DBI</b> specification for more background details.</p>
<p>In both circumstances, the <b>DBI</b> code ends up calling the dbd_st_finish3() method (if you provide a mapping for dbd_st_finish3() in <i>dbdimp.h</i>), or dbd_st_finish() otherwise. The difference is that dbd_st_finish3() takes a third argument which is an &quot;int&quot; with the value 1 if it is being called from a destroy() method and 0 otherwise.</p>
<p>Note that <b>DBI</b> v1.32 and earlier test on dbd_db_finish3() to call dbd_st_finish3(); if you provide dbd_st_finish3(), either define dbd_db_finish3() too, or insist on <b>DBI</b> v1.33 or later.</p>
<p>All it <i>needs</i> to do is turn off the <i>Active</i> flag for the <i>sth</i>. It will only be called by <i>Driver.xst</i> code, if the driver has set <i>ACTIVE</i> to on for the <i>sth</i>.</p>
<p>Outline example:</p>

<pre>  int dbd_st_finish3(SV* sth, imp_sth_t* imp_sth, int from_destroy) {
      if (DBIc_ACTIVE(imp_sth))
      {
          /* close cursor or equivalent action */
          DBIc_ACTIVE_off(imp_sth);
      }
      return 1;
  }
</pre>
<p>The from_destroy parameter is true if dbd_st_finish3() is being called from DESTROY() - and so the statement is about to be destroyed. For many drivers there is no point in doing anything more than turning off the <i>Active</i> flag in this case.</p>
<p>The function returns <i>TRUE</i> for success, <i>FALSE</i> otherwise, but there isn't a lot anyone can do to recover if there is an error.</p>
<p><i>The dbd_st_destroy method</i></p>
<p>This function is the private part of the statement handle destructor.</p>

<pre>  void dbd_st_destroy(SV* sth, imp_sth_t* imp_sth) {
      ... /* any clean-up that's needed */
      DBIc_IMPSET_off(imp_sth); /* let DBI know we've done it   */
  }
</pre>
<p>The <b>DBI</b> <i>Driver.xst</i> code will call dbd_st_finish() for you, if the <i>sth</i> has the <i>ACTIVE</i> flag set, before calling dbd_st_destroy().</p>
<p><i>The dbd_st_STORE_attrib and dbd_st_FETCH_attrib methods</i></p>
<p>These functions correspond to dbd_db_STORE() and dbd_db_FETCH() attrib above, except that they are for statement handles. See above.</p>

<pre>  int dbd_st_STORE_attrib(SV* sth, imp_sth_t* imp_sth, SV* keysv,
                          SV* valuesv);
  SV* dbd_st_FETCH_attrib(SV* sth, imp_sth_t* imp_sth, SV* keysv);
</pre>
<p><i>The dbd_bind_ph method</i></p>
<p>This function is internally used by the bind_param() method, the bind_param_inout() method and by the <b>DBI</b> <i>Driver.xst</i> code if execute() is called with any bind parameters.</p>

<pre>  int dbd_bind_ph (SV *sth, imp_sth_t *imp_sth, SV *param,
                   SV *value, IV sql_type, SV *attribs,
                   int is_inout, IV maxlen);
</pre>
<p>The <i>param</i> argument holds an &quot;IV&quot; with the parameter number (1, 2, ...). The <i>value</i> argument is the parameter value and <i>sql_type</i> is its type.</p>
<p>If your driver does not support bind_param_inout() then you should ignore <i>maxlen</i> and croak if <i>is_inout</i> is <i>TRUE</i>.</p>
<p>If your driver <i>does</i> support bind_param_inout() then you should note that <i>value</i> is the &quot;SV&quot; <i>after</i> dereferencing the reference passed to bind_param_inout().</p>
<p>In drivers of simple databases the function will, for example, store the value in a parameter array and use it later in dbd_st_execute(). See the <b>DBD::mysql</b> driver for an example.</p>
<p><i>Implementing bind_param_inout support</i></p>
<p>To provide support for parameters bound by reference rather than by value, the driver must do a number of things. First, and most importantly, it must note the references and stash them in its own driver structure. Secondly, when a value is bound to a column, the driver must discard any previous reference bound to the column. On each execute, the driver must evaluate the references and internally bind the values resulting from the references. This is only applicable if the user writes:</p>

<pre>  $sth-&gt;execute;
</pre>
<p>If the user writes:</p>

<pre>  $sth-&gt;execute(@values);
</pre>
<p>then <b>DBI</b> automatically calls the binding code for each element of <i>@values</i><i></i>. These calls are indistinguishable from explicit user calls to bind_param().</p> <h3>C/XS version of Makefile.PL</h3>
<p>The <i>Makefile.PL</i> file for a C/XS driver is similar to the code needed for a pure Perl driver, but there are a number of extra bits of information needed by the build system.</p>
<p>For example, the attributes list passed to WriteMakefile() needs to specify the object files that need to be compiled and built into the shared object (DLL). This is often, but not necessarily, just <i>dbdimp.o</i> (unless that should be <i>dbdimp.obj</i> because you're building on MS Windows).</p>
<p>Note that you can reliably determine the extension of the object files from the <i>$Config</i><i>{obj_ext}</i> values, and there are many other useful pieces of configuration information lurking in that hash. You get access to it with:</p>

<pre>    use Config;
</pre> <h3>Methods which do not need to be written</h3>
<p>The <b>DBI</b> code implements the majority of the methods which are accessed using the notation &quot;DBI-&gt;function()&quot;, the only exceptions being &quot;DBI-&gt;connect()&quot; and &quot;DBI-&gt;data_sources()&quot; which require support from the driver.</p>
<p>The <b>DBI</b> code implements the following documented driver, database and statement functions which do not need to be written by the <b>DBD</b> driver writer.</p>
<dl> 
<dt>$dbh-&gt;<b>do()</b></dt> 
<dd>The default implementation of this function prepares, executes and destroys the statement. This can be replaced if there is a better way to implement this, such as &quot;EXECUTE IMMEDIATE&quot; which can sometimes be used if there are no parameters.</dd> 
<dt>$h-&gt;<b>errstr()</b></dt> 
 
<dt>$h-&gt;<b>err()</b></dt> 
 
<dt>$h-&gt;<b>state()</b></dt> 
 
<dt>$h-&gt;<b>trace()</b></dt> 
<dd>The <b>DBD</b> driver does not need to worry about these routines at all.</dd> 
<dt>$h-&gt;{ChopBlanks}</dt> 
<dd>This attribute needs to be honored during fetch() operations, but does not need to be handled by the attribute handling code.</dd> 
<dt>$h-&gt;{RaiseError}</dt> 
<dd>The <b>DBD</b> driver does not need to worry about this attribute at all.</dd> 
<dt>$h-&gt;{PrintError}</dt> 
<dd>The <b>DBD</b> driver does not need to worry about this attribute at all.</dd> 
<dt>$sth-&gt;<b>bind_col()</b></dt> 
<dd>Assuming the driver uses the &quot;DBIc_DBISTATE(imp_xxh)-&gt;get_fbav()&quot; function (C drivers, see below), or the &quot;$sth-&gt;_set_fbav($data)&quot; method (Perl drivers) the driver does not need to do anything about this routine.</dd> 
<dt>$sth-&gt;<b>bind_columns()</b></dt> 
<dd>Regardless of whether the driver uses &quot;DBIc_DBISTATE(imp_xxh)-&gt;get_fbav()&quot;, the driver does not need to do anything about this routine as it simply iteratively calls &quot;$sth-&gt;bind_col()&quot;.</dd>
</dl>
<p>The <b>DBI</b> code implements a default implementation of the following functions which do not need to be written by the <b>DBD</b> driver writer unless the default implementation is incorrect for the Driver.</p>
<dl> 
<dt>$dbh-&gt;<b>quote()</b></dt> 
<dd>This should only be written if the database does not accept the ANSI SQL standard for quoting strings, with the string enclosed in single quotes and any embedded single quotes replaced by two consecutive single quotes. <p>For the two argument form of quote, you need to implement the type_info() method to provide the information that quote needs.</p> </dd> 
<dt>$dbh-&gt;<b>ping()</b></dt> 
<dd>This should be implemented as a simple efficient way to determine whether the connection to the database is still alive. Typically code like this:  <pre>  sub ping {
      my $dbh = shift;
      $sth = $dbh-&gt;prepare_cached(q{
          select * from A_TABLE_NAME where 1=0
      }) or return 0;
      $sth-&gt;execute or return 0;
      $sth-&gt;finish;
      return 1;
  }
    </pre> <p>where <i>A_TABLE_NAME</i> is the name of a table that always exists (such as a database system catalogue).</p> </dd> 
<dt>$drh-&gt;default_user</dt> 
<dd>The default implementation of default_user will get the database username and password fields from $ENV{DBI_USER} and $ENV{DBI_PASS}. You can override this method. It is called as follows:  <pre>  ($user, $pass) = $drh-&gt;default_user($user, $pass, $attr)
    </pre> </dd>
</dl> <h2>METADATA METHODS</h2>
<p>The exposition above ignores the <b>DBI</b> MetaData methods. The metadata methods are all associated with a database handle.</p> <h3>Using DBI::DBD::Metadata</h3>
<p>The <b>DBI::DBD::Metadata</b> module is a good semi-automatic way for the developer of a <b>DBD</b> module to write the get_info() and type_info() functions quickly and accurately.</p>
<p><i>Generating the get_info method</i></p>
<p>Prior to <b>DBI</b> v1.33, this existed as the method write_getinfo_pm() in the <b>DBI::DBD</b> module. From <b>DBI</b> v1.33, it exists as the method write_getinfo_pm() in the <b>DBI::DBD::Metadata</b> module. This discussion assumes you have <b>DBI</b> v1.33 or later.</p>
<p>You examine the documentation for write_getinfo_pm() using:</p>

<pre>    perldoc DBI::DBD::Metadata
</pre>
<p>To use it, you need a Perl <b>DBI</b> driver for your database which implements the get_info() method. In practice, this means you need to install <b>DBD::ODBC</b>, an ODBC driver manager, and an ODBC driver for your database.</p>
<p>With the pre-requisites in place, you might type:</p>

<pre>    perl -MDBI::DBD::Metadata -we \
       &quot;write_getinfo_pm (qw{ dbi:ODBC:foo_db username password Driver })&quot;
</pre>
<p>The procedure writes to standard output the code that should be added to your <i>Driver.pm</i> file and the code that should be written to <i>lib/DBD/Driver/GetInfo.pm</i>.</p>
<p>You should review the output to ensure that it is sensible.</p>
<p><i>Generating the type_info method</i></p>
<p>Given the idea of the write_getinfo_pm() method, it was not hard to devise a parallel method, write_typeinfo_pm(), which does the analogous job for the <b>DBI</b> type_info_all() metadata method. The write_typeinfo_pm() method was added to <b>DBI</b> v1.33.</p>
<p>You examine the documentation for write_typeinfo_pm() using:</p>

<pre>    perldoc DBI::DBD::Metadata
</pre>
<p>The setup is exactly analogous to the mechanism described in &quot;Generating the get_info method&quot;.</p>
<p>With the pre-requisites in place, you might type:</p>

<pre>    perl -MDBI::DBD::Metadata -we \
       &quot;write_typeinfo_pm (qw{ dbi:ODBC:foo_db username password Driver })&quot;
</pre>
<p>The procedure writes to standard output the code that should be added to your <i>Driver.pm</i> file and the code that should be written to <i>lib/DBD/Driver/TypeInfo.pm</i>.</p>
<p>You should review the output to ensure that it is sensible.</p> <h3>Writing DBD::Driver::db::get_info</h3>
<p>If you use the <b>DBI::DBD::Metadata</b> module, then the code you need is generated for you.</p>
<p>If you decide not to use the <b>DBI::DBD::Metadata</b> module, you should probably borrow the code from a driver that has done so (e.g. <b>DBD::Informix</b> from version 1.05 onwards) and crib the code from there, or look at the code that generates that module and follow that. The method in <i>Driver.pm</i> will be very simple; the method in <i>lib/DBD/Driver/GetInfo.pm</i> is not very much more complex unless your DBMS itself is much more complex.</p>
<p>Note that some of the <b>DBI</b> utility methods rely on information from the get_info() method to perform their operations correctly. See, for example, the quote_identifier() and quote methods, discussed below.</p> <h3>Writing DBD::Driver::db::type_info_all</h3>
<p>If you use the &quot;DBI::DBD::Metadata&quot; module, then the code you need is generated for you.</p>
<p>If you decide not to use the &quot;DBI::DBD::Metadata&quot; module, you should probably borrow the code from a driver that has done so (e.g. &quot;DBD::Informix&quot; from version 1.05 onwards) and crib the code from there, or look at the code that generates that module and follow that. The method in <i>Driver.pm</i> will be very simple; the method in <i>lib/DBD/Driver/TypeInfo.pm</i> is not very much more complex unless your DBMS itself is much more complex.</p> <h3>Writing DBD::Driver::db::type_info</h3>
<p>The guidelines on writing this method are still not really clear. No sample implementation is available.</p> <h3>Writing DBD::Driver::db::table_info</h3>
<pre> *FIX ME* The guidelines on writing this method have not been written yet.
 No sample implementation is available.
</pre> <h3>Writing DBD::Driver::db::column_info</h3>
<pre> *FIX ME* The guidelines on writing this method have not been written yet.
 No sample implementation is available.
</pre> <h3>Writing DBD::Driver::db::primary_key_info</h3>
<pre> *FIX ME* The guidelines on writing this method have not been written yet.
 No sample implementation is available.
</pre> <h3>Writing DBD::Driver::db::primary_key</h3>
<pre> *FIX ME* The guidelines on writing this method have not been written yet.
 No sample implementation is available.
</pre> <h3>Writing DBD::Driver::db::foreign_key_info</h3>
<pre> *FIX ME* The guidelines on writing this method have not been written yet.
 No sample implementation is available.
</pre> <h3>Writing DBD::Driver::db::tables</h3>
<p>This method generates an array of names in a format suitable for being embedded in SQL statements in places where a table name is expected.</p>
<p>If your database hews close enough to the SQL standard or if you have implemented an appropriate table_info() function and and the appropriate quote_identifier() function, then the <b>DBI</b> default version of this method will work for your driver too.</p>
<p>Otherwise, you have to write a function yourself, such as:</p>

<pre>    sub tables
    {
        my($dbh, $cat, $sch, $tab, $typ) = @_;
        my(@res);
        my($sth) = $dbh-&gt;table_info($cat, $sch, $tab, $typ);
        my(@arr);
        while (@arr = $sth-&gt;fetchrow_array)
        {
            push @res, $dbh-&gt;quote_identifier($arr[0], $arr[1], $arr[2]);
        }
        return @res;
    }
</pre>
<p>See also the default implementation in <i>DBI.pm</i>.</p> <h3>Writing DBD::Driver::db::quote</h3>
<p>This method takes a value and converts it into a string suitable for embedding in an SQL statement as a string literal.</p>
<p>If your DBMS accepts the SQL standard notation for strings (single quotes around the string as a whole with any embedded single quotes doubled up), then you do not need to write this method as <b>DBI</b> provides a default method that does it for you.</p>
<p>If your DBMS uses an alternative notation or escape mechanism, then you need to provide an equivalent function. For example, suppose your DBMS used C notation with double quotes around the string and backslashes escaping both double quotes and backslashes themselves. Then you might write the function as:</p>

<pre>    sub quote
    {
        my($dbh, $str) = @_;
        $str =~ s/[&quot;\\]/\\$&amp;/gmo;
        return qq{&quot;$str&quot;};
    }
</pre>
<p>Handling newlines and other control characters is left as an exercise for the reader.</p>
<p>This sample method ignores the <i>$data_type</i><i></i> indicator which is the optional second argument to the method.</p> <h3>Writing DBD::Driver::db::quote_identifier</h3>
<p>This method is called to ensure that the name of the given table (or other database object) can be embedded into an SQL statement without danger of misinterpretation. The result string should be usable in the text of an SQL statement as the identifier for a table.</p>
<p>If your DBMS accepts the SQL standard notation for quoted identifiers (which uses double quotes around the identifier as a whole, with any embedded double quotes doubled up) and accepts <i>&quot;schema&quot;.&quot;identifier&quot;</i> (and <i>&quot;catalog&quot;.&quot;schema&quot;.&quot;identifier&quot;</i> when a catalog is specified), then you do not need to write this method as <b>DBI</b> provides a default method that does it for you.</p>
<p>In fact, even if your DBMS does not handle exactly that notation but you have implemented the get_info() method and it gives the correct responses, then it will work for you. If your database is fussier, then you need to implement your own version of the function.</p>
<p>For example, <b>DBD::Informix</b> has to deal with an environment variable <i>DELIMIDENT</i>. If it is not set, then the DBMS treats names enclosed in double quotes as strings rather than names, which is usually a syntax error. Additionally, the catalog portion of the name is separated from the schema and table by a different delimiter (colon instead of dot), and the catalog portion is never enclosed in quotes. (Fortunately, valid strings for the catalog will never contain weird characters that might need to be escaped, unless you count dots, dashes, slashes and at-signs as weird.) Finally, an Informix database can contain objects that cannot be accessed because they were created by a user with the <i>DELIMIDENT</i> environment variable set, but the current user does not have it set. By design choice, the quote_identifier() method encloses those identifiers in double quotes anyway, which generally triggers a syntax error, and the metadata methods which generate lists of tables etc omit those identifiers from the result sets.</p>

<pre>    sub quote_identifier
    {
        my($dbh, $cat, $sch, $obj) = @_;
        my($rv) = &quot;&quot;;
        my($qq) = (defined $ENV{DELIMIDENT}) ? '&quot;' : '';
        $rv .= qq{$cat:} if (defined $cat);
        if (defined $sch)
        {
            if ($sch !~ m/^\w+$/o)
            {
                $qq = '&quot;';
                $sch =~ s/$qq/$qq$qq/gm;
            }
            $rv .= qq{$qq$sch$qq.};
        }
        if (defined $obj)
        {
            if ($obj !~ m/^\w+$/o)
            {
                $qq = '&quot;';
                $obj =~ s/$qq/$qq$qq/gm;
            }
            $rv .= qq{$qq$obj$qq};
        }
        return $rv;
    }
</pre>
<p>Handling newlines and other control characters is left as an exercise for the reader.</p>
<p>Note that there is an optional fourth parameter to this function which is a reference to a hash of attributes; this sample implementation ignores that.</p>
<p>This sample implementation also ignores the single-argument variant of the method.</p> <h2>TRACING</h2>
<p>Tracing in DBI is controlled with a combination of a trace level and a set of flags which together are known as the trace settings. The trace settings are stored in a single integer and divided into levels and flags by a set of masks (&quot;DBIc_TRACE_LEVEL_MASK&quot; and &quot;DBIc_TRACE_FLAGS_MASK&quot;).</p>
<p>Each handle has it's own trace settings and so does the DBI. When you call a method the DBI merges the handles settings into its own for the duration of the call: the trace flags of the handle are OR'd into the trace flags of the DBI, and if the handle has a higher trace level then the DBI trace level is raised to match it. The previous DBI trace settings are restored when the called method returns.</p> <h3>Trace Level</h3>
<p>The trace level is the first 4 bits of the trace settings (masked by &quot;DBIc_TRACE_FLAGS_MASK&quot;) and represents trace levels of 1 to 15. Do not output anything at trace levels less than 3 as they are reserved for DBI.</p>
<p>For advice on what to output at each level see &quot;Trace Levels&quot; in DBI.</p>
<p>To test for a trace level you can use the &quot;DBIc_TRACE_LEVEL&quot; macro like this:</p>

<pre>  if (DBIc_TRACE_LEVEL(imp_xxh) &gt;= 2) {
      PerlIO_printf(DBIc_LOGPIO(imp_xxh), &quot;foobar&quot;);
  }
</pre>
<p>Also <b>note</b> the use of PerlIO_printf which you should always use for tracing and never the C &quot;stdio.h&quot; I/O functions.</p> <h3>Trace Flags</h3>
<p>Trace flags are used to enable tracing of specific activities within the DBI and drivers. The DBI defines some trace flags and drivers can define others. DBI trace flag names begin with a capital letter and driver specific names begin with a lowercase letter. For a list of DBI defined trace flags see &quot;Trace Flags&quot; in DBI.</p>
<p>If you want to use private trace flags you'll probably want to be able to set them by name. Drivers are expected to override the parse_trace_flag (note the singular) and check if $trace_flag_name is a driver specific trace flags and, if not, then call the DBIs default <b>parse_trace_flag()</b>. To do that you'll need to define a <b>parse_trace_flag()</b> method like this:</p>

<pre>  sub parse_trace_flag {
      my ($h, $name) = @_;
      return 0x01000000 if $name eq 'foo';
      return 0x02000000 if $name eq 'bar';
      return 0x04000000 if $name eq 'baz';
      return 0x08000000 if $name eq 'boo';
      return 0x10000000 if $name eq 'bop';
      return $h-&gt;SUPER::parse_trace_flag($name);
  }
</pre>
<p>All private flag names must be lowercase, and all private flags must be in the top 8 of the 32 bits of DBIc_TRACE_FLAGS(imp) i.e., 0xFF000000.</p>
<p>If you've defined a <b>parse_trace_flag()</b> method in ::db you'll also want it in ::st, so just alias it in:</p>

<pre>  *parse_trace_flag = \&amp;DBD::foo:db::parse_trace_flag;
</pre>
<p>You may want to act on the current 'SQL' trace flag that DBI defines to output SQL prepared/executed as DBI currently does not do SQL tracing.</p> <h3>Trace Macros</h3>
<p>Access to the trace level and trace flags is via a set of macros.</p>

<pre>  DBIc_TRACE_SETTINGS(imp) returns the trace settings
  DBIc_TRACE_LEVEL(imp) returns the trace level
  DBIc_TRACE_FLAGS(imp) returns the trace flags
  DBIc_TRACE(imp, flags, flaglevel, level)
  e.g.,
  DBIc_TRACE(imp, 0, 0, 4)
    if level &gt;= 4
  DBIc_TRACE(imp, DBDtf_FOO, 2, 4)
    if tracing DBDtf_FOO &amp; level&gt;=2 or level&gt;=4
  DBIc_TRACE(imp, DBDtf_FOO, 2, 0)
    as above but never trace just due to level
</pre> <h2>WRITING AN EMULATION LAYER FOR AN OLD PERL INTERFACE</h2>
<p>Study <i>Oraperl.pm</i> (supplied with <b>DBD::Oracle</b>) and <i>Ingperl.pm</i> (supplied with <b>DBD::Ingres</b>) and the corresponding <i>dbdimp.c</i> files for ideas.</p>
<p>Note that the emulation code sets &quot;$dbh-&gt;{CompatMode} = 1;&quot; for each connection so that the internals of the driver can implement behaviour compatible with the old interface when dealing with those handles.</p> <h3>Setting emulation perl variables</h3>
<p>For example, ingperl has a <i>$sql_rowcount</i><i></i> variable. Rather than try to manually update this in <i>Ingperl.pm</i> it can be done faster in C code. In dbd_init():</p>

<pre>  sql_rowcount = perl_get_sv(&quot;Ingperl::sql_rowcount&quot;, GV_ADDMULTI);
</pre>
<p>In the relevant places do:</p>

<pre>  if (DBIc_COMPAT(imp_sth))     /* only do this for compatibility mode handles */
      sv_setiv(sql_rowcount, the_row_count);
</pre> <h2>OTHER MISCELLANEOUS INFORMATION</h2> <h3>The imp_xyz_t types</h3>
<p>Any handle has a corresponding C structure filled with private data. Some of this data is reserved for use by <b>DBI</b> (except for using the DBIc macros below), some is for you. See the description of the <i>dbdimp.h</i> file above for examples. Most functions in <i>dbdimp.c</i> are passed both the handle &quot;xyz&quot; and a pointer to &quot;imp_xyz&quot;. In rare cases, however, you may use the following macros:</p>
<dl> 
<dt>D_imp_dbh(dbh)</dt> 
<dd>Given a function argument <i>dbh</i>, declare a variable <i>imp_dbh</i> and initialize it with a pointer to the handles private data. Note: This must be a part of the function header, because it declares a variable.</dd> 
<dt>D_imp_sth(sth)</dt> 
<dd>Likewise for statement handles.</dd> 
<dt>D_imp_xxx(h)</dt> 
<dd>Given any handle, declare a variable <i>imp_xxx</i> and initialize it with a pointer to the handles private data. It is safe, for example, to cast <i>imp_xxx</i> to &quot;imp_dbh_t*&quot;, if &quot;DBIc_TYPE(imp_xxx) == DBIt_DB&quot;. (You can also call &quot;sv_derived_from(h, &quot;DBI::db&quot;)&quot;, but that's much slower.)</dd> 
<dt>D_imp_dbh_from_sth</dt> 
<dd>Given a <i>imp_sth</i>, declare a variable <i>imp_dbh</i> and initialize it with a pointer to the parent database handle's implementors structure.</dd>
</dl> <h3>Using DBIc_IMPSET_on</h3>
<p>The driver code which initializes a handle should use DBIc_IMPSET_on() as soon as its state is such that the cleanup code must be called. When this happens is determined by your driver code.</p>
<p><b>Failure to call this can lead to corruption of data structures.</b></p>
<p>For example, <b>DBD::Informix</b> maintains a linked list of database handles in the driver, and within each handle, a linked list of statements. Once a statement is added to the linked list, it is crucial that it is cleaned up (removed from the list). When <b><i>DBIc_IMPSET_on()</i></b><i></i> was being called too late, it was able to cause all sorts of problems.</p> <h3>Using <b>DBIc_is()</b>, <b>DBIc_has()</b>, <b>DBIc_on()</b> and <b>DBIc_off()</b></h3>
<p>Once upon a long time ago, the only way of handling the internal <b>DBI</b> boolean flags/attributes was through macros such as:</p>

<pre>  DBIc_WARN       DBIc_WARN_on        DBIc_WARN_off
  DBIc_COMPAT     DBIc_COMPAT_on      DBIc_COMPAT_off
</pre>
<p>Each of these took an <i>imp_xxh</i> pointer as an argument.</p>
<p>Since then, new attributes have been added such as <i>ChopBlanks</i>, <i>RaiseError</i> and <i>PrintError</i>, and these do not have the full set of macros. The approved method for handling these is now the four macros:</p>

<pre>  DBIc_is(imp, flag)
  DBIc_has(imp, flag)       an alias for DBIc_is
  DBIc_on(imp, flag)
  DBIc_off(imp, flag)
  DBIc_set(imp, flag, on)   set if on is true, else clear
</pre>
<p>Consequently, the &quot;DBIc_XXXXX&quot; family of macros is now mostly deprecated and new drivers should avoid using them, even though the older drivers will probably continue to do so for quite a while yet. However...</p>
<p>There is an <i>important exception</i> to that. The <i>ACTIVE</i> and <i>IMPSET</i> flags should be set via the DBIc_ACTIVE_on() and DBIc_IMPSET_on() macros, and unset via the DBIc_ACTIVE_off() and DBIc_IMPSET_off() macros.</p> <h3>Using the <b>get_fbav()</b> method</h3>
<p><b>THIS IS CRITICAL for C/XS drivers</b>.</p>
<p>The &quot;$sth-&gt;bind_col()&quot; and &quot;$sth-&gt;bind_columns()&quot; documented in the <b>DBI</b> specification do not have to be implemented by the driver writer because <b>DBI</b> takes care of the details for you.</p>
<p>However, the key to ensuring that bound columns work is to call the function &quot;DBIc_DBISTATE(imp_xxh)-&gt;get_fbav()&quot; in the code which fetches a row of data.</p>
<p>This returns an &quot;AV&quot;, and each element of the &quot;AV&quot; contains the &quot;SV&quot; which should be set to contain the returned data.</p>
<p>The pure Perl equivalent is the &quot;$sth-&gt;_set_fbav($data)&quot; method, as described in the part on pure Perl drivers.</p> <h3>Casting strings to Perl types based on a SQL type</h3>
<p>DBI from 1.611 (and DBIXS_REVISION 13606) defines the sql_type_cast_svpv method which may be used to cast a string representation of a value to a more specific Perl type based on a SQL type. You should consider using this method when processing bound column data as it provides some support for the TYPE bind_col attribute which is rarely used in drivers.</p>

<pre>  int sql_type_cast_svpv(pTHX_ SV *sv, int sql_type, U32 flags, void *v)
</pre>
<p>&quot;sv&quot; is what you would like cast, &quot;sql_type&quot; is one of the DBI defined SQL types (e.g., &quot;SQL_INTEGER&quot;) and &quot;flags&quot; is a bitmask as follows:</p>
<dl> 
<dt>DBIstcf_STRICT</dt> 
<dd>If set this indicates you want an error state returned if the cast cannot be performed.</dd> 
<dt>DBIstcf_DISCARD_STRING</dt> 
<dd>If set and the pv portion of the &quot;sv&quot; is cast then this will cause sv's pv to be freed up.</dd>
</dl>
<p>sql_type_cast_svpv returns the following states:</p>

<pre> -2 sql_type is not handled - sv not changed
 -1 sv is undef, sv not changed
  0 sv could not be cast cleanly and DBIstcf_STRICT was specified
  1 sv could not be case cleanly and DBIstcf_STRICT was not specified
  2 sv was cast ok
</pre>
<p>The current implementation of sql_type_cast_svpv supports &quot;SQL_INTEGER&quot;, &quot;SQL_DOUBLE&quot; and &quot;SQL_NUMERIC&quot;. &quot;SQL_INTEGER&quot; uses sv_2iv and hence may set IV, UV or NV depending on the number. &quot;SQL_DOUBLE&quot; uses sv_2nv so may set NV and &quot;SQL_NUMERIC&quot; will set IV or UV or NV.</p>
<p>DBIstcf_STRICT should be implemented as the StrictlyTyped attribute and DBIstcf_DISCARD_STRING implemented as the DiscardString attribute to the bind_col method and both default to off.</p>
<p>See DBD::Oracle for an example of how this is used.</p> <h2>SUBCLASSING DBI DRIVERS</h2>
<p>This is definitely an open subject. It can be done, as demonstrated by the <b>DBD::File</b> driver, but it is not as simple as one might think.</p>
<p>(Note that this topic is different from subclassing the <b>DBI</b>. For an example of that, see the <i>t/subclass.t</i> file supplied with the <b>DBI</b>.)</p>
<p>The main problem is that the <i>dbh</i>'s and <i>sth</i>'s that your connect() and prepare() methods return are not instances of your <b>DBD::Driver::db</b> or <b>DBD::Driver::st</b> packages, they are not even derived from it. Instead they are instances of the <b>DBI::db</b> or <b>DBI::st</b> classes or a derived subclass. Thus, if you write a method mymethod() and do a</p>

<pre>  $dbh-&gt;mymethod()
</pre>
<p>then the autoloader will search for that method in the package <b>DBI::db</b>. Of course you can instead to a</p>

<pre>  $dbh-&gt;func('mymethod')
</pre>
<p>and that will indeed work, even if mymethod() is inherited, but not without additional work. Setting <i>@ISA</i><i></i> is not sufficient.</p> <h3>Overwriting methods</h3>
<p>The first problem is, that the connect() method has no idea of subclasses. For example, you cannot implement base class and subclass in the same file: The install_driver() method wants to do a</p>

<pre>  require DBD::Driver;
</pre>
<p>In particular, your subclass <b>has</b> to be a separate driver, from the view of <b>DBI</b>, and you cannot share driver handles.</p>
<p>Of course that's not much of a problem. You should even be able to inherit the base classes connect() method. But you cannot simply overwrite the method, unless you do something like this, quoted from <b>DBD::CSV</b>:</p>

<pre>  sub connect ($$;$$$) {
      my ($drh, $dbname, $user, $auth, $attr) = @_;
      my $this = $drh-&gt;DBD::File::dr::connect($dbname, $user, $auth, $attr);
      if (!exists($this-&gt;{csv_tables})) {
          $this-&gt;{csv_tables} = {};
      }
      $this;
  }
</pre>
<p>Note that we cannot do a</p>

<pre>  $drh-&gt;SUPER::connect($dbname, $user, $auth, $attr);
</pre>
<p>as we would usually do in a an OO environment, because <i>$drh</i><i></i> is an instance of <b>DBI::dr</b>. And note, that the connect() method of <b>DBD::File</b> is able to handle subclass attributes. See the description of Pure Perl drivers above.</p>
<p>It is essential that you always call superclass method in the above manner. However, that should do.</p> <h3>Attribute handling</h3>
<p>Fortunately the <b>DBI</b> specifications allow a simple, but still performant way of handling attributes. The idea is based on the convention that any driver uses a prefix <i>driver_</i> for its private methods. Thus it's always clear whether to pass attributes to the super class or not. For example, consider this STORE() method from the <b>DBD::CSV</b> class:</p>

<pre>  sub STORE {
      my ($dbh, $attr, $val) = @_;
      if ($attr !~ /^driver_/) {
          return $dbh-&gt;DBD::File::db::STORE($attr, $val);
      }
      if ($attr eq 'driver_foo') {
      ...
  }
</pre> <h2>AUTHORS</h2>
<p>Jonathan Leffler &lt;jleffler@us.ibm.com&gt; (previously &lt;jleffler@informix.com&gt;), Jochen Wiedmann &lt;joe@ispsoft.de&gt;, Steffen Goeldner &lt;sgoeldner@cpan.org&gt;, and Tim Bunce &lt;dbi-users@perl.org&gt;.</p>
