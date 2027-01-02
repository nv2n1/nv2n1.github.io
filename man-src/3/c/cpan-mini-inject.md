---
title: "CPAN::Mini::Inject(3)"
name: "cpan-mini-inject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-mini-inject/"
description: "CPAN::Mini::Inject – Inject modules into a CPAN::Mini mirror."
---

<p>CPAN::Mini::Inject – Inject modules into a CPAN::Mini mirror.</p> <h2>SYNOPSIS</h2>
<p>If you're not going to customize the way CPAN::Mini::Inject works you probably want to look at the mcpani command instead.</p><pre><code>    use CPAN::Mini::Inject;
    $mcpi=CPAN::Mini::Inject-&gt;new;
    $mcpi-&gt;parsecfg('t/.mcpani/config');
    $mcpi-&gt;add(
      module   =&gt; 'CPAN::Mini::Inject',
    authorid =&gt; 'SSORICHE',
    version  =&gt; ' 0.01',
    file     =&gt; 'mymodules/CPAN-Mini-Inject-0.01.tar.gz'
  );
    $mcpi-&gt;writelist;
    $mcpi-&gt;update_mirror;
    $mcpi-&gt;inject;</code></pre><h2>DESCRIPTION</h2>
<p>CPAN::Mini::Inject uses CPAN::Mini to build or update a <i>local</i> CPAN mirror from a <i>remote</i> one. It adds two extra features:</p>
<p>1. an additional <i>repository</i> of distribution files and related information (author and module versions), separate from the local and remote mirrors, to which you can add your own distribution files.</p>
<p>2. the ability to <i>inject</i> the distribution files from your <i>repository</i> into a <i>local</i> CPAN mirror.</p> <h2>METHODS</h2>
<p>Each method in CPAN::Mini::Inject returns a CPAN::Mini::Inject object which allows method chaining. For example:</p>

<pre>    my $mcpi=CPAN::Mini::Inject-&gt;new;
    $mcpi-&gt;parsecfg
         -&gt;update_mirror
         -&gt;inject;
</pre>
<p>A &quot;CPAN::Mini::Inject&quot; ISA CPAN::Mini. Refer to the documentation for that module for details of the interface &quot;CPAN::Mini::Inject&quot; inherits from it.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new CPAN::Mini::Inject object.</dd> 
<dt>config_class( [CLASS] )</dt> 
<dd>Returns the name of the class used to handle the configuration. Also see &quot;default_config_class&quot;.</dd> 
<dt>config( [HASHREF] )</dt> 
<dd>With a hashref argument, sets the config data. <p>Returns the current configuration hash.</p> </dd> 
<dt>&quot;default_config_class&quot;</dt> 
 
<dt>loadcfg( [FILENAME] )</dt> 
<dd>This is a bridge to CPAN::Mini::Inject::Config's loadconfig. It sets the filename for the configuration, or uses one of the defaults.</dd> 
<dt>parsecfg()</dt> 
<dd>This is a bridge to CPAN::Mini::Inject::Config's parseconfig.</dd> 
<dt>site( [SITE] )</dt> 
<dd>With an argument, set the site to use to contact CPAN. Returns the site setting, or, if the site has not be set (or was set to undef), returns the empty string.</dd> 
<dt>&quot;testremote&quot;</dt> 
<dd>Test each site listed in the remote parameter of the config file by performing a get on each site in order for authors/01mailrc.txt.gz. The first site to respond successfully is set as the instance variable site.  <pre> print &quot;$mcpi-&gt;{site}\n&quot;; # ftp://ftp.cpan.org/pub/CPAN
    </pre> <p>&quot;testremote&quot; accepts an optional parameter to enable verbose mode.</p> </dd> 
<dt>&quot;update_mirror&quot;</dt> 
<dd>This is a subclass of CPAN::Mini.</dd> 
<dt>&quot;add&quot;</dt> 
<dd>Add a new distribution to the repository. The &quot;add&quot; method copies the distribution file into the repository with the same structure as a CPAN site. For example, <i>CPAN-Mini-Inject-0.01.tar.gz</i> with author &quot;SSORICHE&quot; is copied to <i>MYCPAN/authors/id/S/SS/SSORICHE</i>. add creates the required directory structure below the repository. <p>Packages found in the distribution will be added to the module list For example both &quot;CPAN::Mini::Inject&quot; and &quot;CPAN::Mini::Inject::Config&quot; will be added to the <i>modulelist</i> file in the repository.</p> <p>Packages will be looked for in the &quot;provides&quot; key of the META file if present, otherwise the files in the dist will be searched. See Dist::Metadata for more information.</p> </dd>
</dl> <ul> <li>module <p>(optional) The package name of the module to add. The distribution file will be searched for modules but you can specify the main one explicitly.</p> </li> <li>authorid <p>(required) The CPAN ID of the module's author. Since this isn't actually CPAN, the ID does not need to exist on CPAN. Typically, this ID uses &quot;[A-Z]&quot; and is three to ten letters. This is not enforced, but other CPAN tools may not like other sorts of names.</p> </li> <li>version <p>(optional) The module's version number. If you don't specify this. &quot;add&quot; will try to extract it from the distribution.</p> </li> <li>file <p>(required) The path to the distribution file.</p> </li>
</ul> 
<pre>  $mcpani-&gt;add(
    module   =&gt; 'Module::Name',
  authorid =&gt; 'SOMEAUTHOR',
  version  =&gt; 0.01,
  file     =&gt; './Module-Name-0.01.tar.gz'
  );
</pre> <dl> 
<dt>&quot;added_modules&quot;</dt> 
<dd>Returns a list of hash references describing the modules added by this instance. Each hashref will contain &quot;file&quot;, &quot;authorid&quot;, and &quot;modules&quot;. The &quot;modules&quot; entry is a hashref of module names and versions included in the &quot;file&quot;. <p>The list is cumulative. There will be one entry for each time &quot;add&quot; was called.</p> <p>This functionality is mostly provided for the included mcpani script to be able to verbosely print all the modules added.</p> </dd> 
<dt>&quot;inject&quot;</dt> 
<dd>Insert modules from the repository into the local CPAN::Mini mirror. inject copies each module into the appropriate directory in the CPAN::Mini mirror and updates the CHECKSUMS file. <p>Passing a value to &quot;inject&quot; enables verbose mode, which lists each module as it's injected.</p> </dd> 
<dt>&quot;updpackages&quot;</dt> 
<dd>Update the CPAN::Mini mirror's modules/02packages.details.txt.gz with the injected module information.</dd> 
<dt>&quot;updauthors&quot;</dt> 
<dd>Update the CPAN::Mini mirror's authors/01mailrc.txt.gz with stub information should the author not actually exist on CPAN</dd> 
<dt>&quot;readlist&quot;</dt> 
<dd>Load the repository's modulelist.</dd> 
<dt>&quot;writelist&quot;</dt> 
<dd>Write to the repository modulelist.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CPAN::Mini</p> <h2>Original Author</h2>
<p>Shawn Sorichetti, &quot;&lt;ssoriche@cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Special thanks to David Bartle, for bringing this module up to date, and resolving the reported bugs.</p>
<p>Thanks to Jozef Kutej &lt;jozef@kutej.net&gt; for numerous patches.</p> <h2>BUGS</h2>
<p>Report issues to the GitHub queue at</p>

<pre>  https://github.com/briandfoy/cpan-mini-inject/issues
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2009 Shawn Sorichetti, Andy Armstrong, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
