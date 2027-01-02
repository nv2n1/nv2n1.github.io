---
title: "Dist::Zilla::Plugin::LocaleTextDomain(3)"
name: "dist-zilla-plugin-localetextdomain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-localetextdomain/"
description: "Dist::Zilla::Plugin::LocaleTextDomain – Compile Local::TextDomain language files"
---

<p>Dist::Zilla::Plugin::LocaleTextDomain - Compile Local::TextDomain language files</p> <h2>Synopsis</h2>
<p>In dist.ini:</p><pre><code>  [ShareDir]
  [LocaleTextDomain]
  textdomain = My-App
  lang_dir = po
  share_dir = share</code></pre><h2>Description</h2>
<p>This plugin compiles GNU gettext language files and adds them into the distribution for use by Locale::TextDomain. This is useful if your distribution maintains gettext language files in a directory, with each file named for a language. The plugin uses &quot;msgfmt&quot; to compile each file and then adds it to the distribution's <i>share</i> directory. You can then use the ShareDir plugin to make sure it gets installed in the right place.</p> <h3>Installation</h3>
<p>By default, Locale::TextDomain searches for language files in the shared directory for your distribution, as defined by File::ShareDir. Prior to v1.21, however, this was not the case. Instead, it searched for files in Perl's @INC directories. If you're stuck with one of these older versions of Locale::TextDomain, you'll have to install the compiled language files into the <i>lib</i> directory in your distribution. To do so, simply set the &quot;share_dir&quot; attribute to &quot;lib&quot;:</p>

<pre>  [LocaleTextDomain]
  textdomain = My-App
  lang_dir = po
  share_dir = lib
</pre>
<p>If your distribution uses ExtUtils::MakeMaker to do the installation, the files will now be installed in the proper location. If it relies on Module::Build, you will have to do a bit of additional work. First, subclass Module::Build by creating <i>inc/Module/Build/MyApp.pm</i> with this code:</p>

<pre>  package Module::Build::MyApp;
  use parent 'Module::Build';
  sub new {
      my ( $class, %p ) = @_;
      my $self = $class-&gt;SUPER::new(%p);
      $self-&gt;add_build_element('mo');
      return $self;
  }
</pre>
<p>Then tell Dist::Zilla to use the subclass via the &quot;mb_class&quot; attribute in <i>dist.ini</i>:</p>

<pre>  [ModuleBuild]
  mb_class = Module::Build::MyApp
</pre>
<p>Now the <i>.mo</i> files will be installed where Locale::TextDomain can find them.</p> <h3>Configuration</h3>
<p>Configuration attributes settable in <i>dist.ini</i> to change the plugin behavior.</p>
<p><i>&quot;textdomain&quot;</i><i></i></p>
<p>The textdomain to use for your language files, as defined by the Locale::TextDomain documentation. This should be the same value declared in each use of Locale::TextDomain in your module. For example, if such lines look like this:</p>

<pre>  use LocaleText::Domain qw(com.example.myApp);
</pre>
<p>Then set it to such in your <i>dist.ini</i></p>

<pre>  [LocaleTextDomain]
  textdomain = com.example.myApp
</pre>
<p>Defaults to the name of your distribution, which is the value that Locale::TextDomain recommends you use.</p>
<p><i>&quot;lang_dir&quot;</i><i></i></p>
<p>The directory containing your language files. Defaults to <i>po</i>.</p>
<p><i>&quot;share_dir&quot;</i><i></i></p>
<p>The name of the distribution directory into which compiled language files should be added. Defaults to &quot;share&quot;.</p>
<p><i>&quot;msgfmt&quot;</i><i></i></p>
<p>The location of the &quot;msgfmt&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;msgfmt&quot;, which should work if it's in your path.</p>
<p><i>&quot;language&quot;</i><i></i></p>
<p>A language to be compiled. May be specified more than once. If not specified, the default will be the list of files in &quot;lang_dir&quot; ending in &quot;lange_file_suffix&quot;.</p>
<p><i>&quot;lang_file_suffix&quot;</i><i></i></p>
<p>Suffix used in the language file names. These are the files your translators maintain in your repository. Defaults to &quot;po&quot;.</p>
<p><i>&quot;bin_file_suffix&quot;</i><i></i></p>
<p>Suffix to use for the compiled language file. Defaults to &quot;mo&quot;.</p>
<p><i>&quot;finder&quot;</i><i></i></p>
<p>File finders to use to look for files to search for strings to extract. May be specified more than once. If not specified, the default will be &quot;:InstallModules&quot; and &quot;:ExecFiles&quot;; that is, files below <i>lib/</i> and executable files marked by e.g. the &quot;ExecDir&quot; plugin. You can also combine default finders with custom ones based on a &quot;FileFinder&quot; plugin. For example:</p>

<pre>  [FileFinder::ByName / MyFiles]
  file = *.pl
  [LocaleTextDomain]
  finder = MyFiles
  finder = :ShareFiles
</pre>
<p>This configuration will extract strings from files that match &quot;*.pl&quot; and all files in a share directory.</p>
<p><i>&quot;xgettext_args&quot;</i><i></i></p>
<p>Extra arguments to be passed to the extractor program. This is an advanced feature that exists for cases where special customization is needed, such as when different keywords are used to mark strings.</p>
<p><i>&quot;override_args&quot;</i><i></i></p>
<p>By default, arguments are passed to the extractor that set the language to &quot;perl&quot; as well as set keywords that tell xgettext how strings are marked (which includes the keywords specified by Locale::TextDomain). If for some reason you don't want that (presumably because you're going to use the &quot;xgettext_args&quot; attribute to configure your own language and keywords), then you can set this attribute to true.</p>
<p><i>&quot;join_existing&quot;</i><i></i></p>
<p>If you have strings in files other than Perl files, you can cause the extractor to be invoked multiple times against different sets of files with different arguments. The strings from all of these other file sets will be joined into your &quot;po&quot; files.</p>
<p>For example, imagine you have a GTK+ app. You have strings in your Perl modules, as usual, but perhaps you also have strings in your Glade files that you want to be translatable. You could write something like this into your <i>dist.ini</i>:</p>

<pre>  [FileFinder::ByName / GladeFiles]
  file = *.ui
  [LocaleTextDomain]
  join_existing = --language=glade %{GladeFiles}f
</pre>
<p>The value of the &quot;join_existing&quot; attribute is the argument list that will be passed to an additional invocation of xgettext. The &quot;%{GladeFiles}f&quot; syntax allows you to use a finder to search for files to be passed to the extractor, but you could also &quot;hard code&quot; one or more files as well.</p>
<p>This attribute is repeatable. If your project also had a JavaScript file with strings, you could just add another line to your &quot;LocaleTextDomain&quot; section:</p>

<pre>  join_existing = -L javascript share/media/app.js
</pre> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
