---
title: "Dist::Zilla::LocaleTextDomain(3)"
name: "dist-zilla-localetextdomain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-localetextdomain/"
description: "Dist::Zilla::LocaleTextDomain – Tools for managing Locale::TextDomain language catalogs"
---

<p>Dist::Zilla::LocaleTextDomain - Tools for managing Locale::TextDomain language catalogs</p> <h2>Synopsis</h2>
<p>In dist.ini:</p><pre><code>  [ShareDir]
  [LocaleTextDomain]
  textdomain = My-App
  share_dir = share</code></pre><p>Scan localizable messages from your Perl libraries into a language template file, po/My-App.pot:</p><pre><code>  dzil msg-scan</code></pre><p>Initialize language translation files:</p><pre><code>  dzil msg-init fr de.UTF-8</code></pre><p>Merge changes to localizable messages into existing translation files:</p><pre><code>  dzil msg-merge</code></pre><p>Compile translation files into message catalogs for testing:</p><pre><code>  dzil msg-compile --dest-dir . fr de.UTF-8</code></pre><p>Binary message catalogs are automatically added to your distribution by the "build" and "release" commands:</p><pre><code>  dzil build
  dzil release</code></pre><h2>Description</h2>
<p>Locale::TextDomain provides a nice interface for localizing your Perl applications. The tools for managing translations, however, is a bit arcane. Fortunately, you can just use this plugin and get all the tools you need to scan your Perl libraries for localizable strings, create a language template, and initialize translation files and keep them up-to-date. All this is assuming that your system has the gettext &lt;http://www.gnu.org/software/gettext/&gt; utilities installed.</p> <h2>The Details</h2>
<p>I put off learning how to use Locale::TextDomain for quite a while because, while the gettext &lt;http://www.gnu.org/software/gettext/&gt; tools are great for translators, the tools for developers were a little more opaque, especially for Perlers used to Locale::Maketext. But I put in the effort while hacking Sqitch. As I had hoped, using it in my code was easy. Using it for my distribution was harder, so I decided to write Dist::Zilla::LocaleTextDomain to make life simpler for developers who manage their distributions with Dist::Zilla.</p>
<p>What follows is a quick tutorial on using Locale::TextDomain and managing its translation files with Dist::Zilla::LocaleTextDomain.</p> <h2>This is my domain</h2>
<p>First thing to do is to start using Locale::TextDomain in your code. Load it into each module with the name of your distribution, as set by the &quot;name&quot; attribute in your <i>dist.ini</i> file. For example, if your <i>dist.ini</i> looks something like this:</p>

<pre>  name    = My-GreatApp
  author  = Homer Simpson &lt;homer@example.com&gt;
  license = Perl_5
</pre>
<p>Then, in you Perl libraries, load Locale::TextDomain like this:</p>

<pre>  use Locale::TextDomain qw(My-GreatApp);
  use Locale::Messages qw(bind_textdomain_filter);
  use Encode;
  $ENV{OUTPUT_CHARSET} = 'UTF-8';
  bind_textdomain_filter 'My-GreatApp' =&gt; \&amp;Encode::decode_utf8;
</pre>
<p>Locale::TextDomain uses the string we pass to it to find localization catalogs, so naturally Dist::Zilla::LocaleTextDomain will use it to put those catalogs in the right place. It's also a best practice to coerce Locale::TextDomain to return character strings, rather than bytes, by setting the $OUTPUT_CHARSET environment variable to &quot;UTF-8&quot; and then binding a filter to decode the resulting strings into Perl character strings. This makes it easier to work with such strings in our application. Just be sure to encode them before outputting them!</p>
<p>Okay, so it's loaded, how do you use it? The documentation for the Locale::TextDomain exported functions is quite comprehensive, and I think you'll find it pretty simple once you get used to it. For example, simple strings are denoted with &quot;__&quot;:</p>

<pre>  say __ 'Hello';
</pre>
<p>If you need to specify variables, use &quot;__x&quot;:</p>

<pre>  say __x(
      'You selected the color {color}',
      color =&gt; $color
  );
</pre>
<p>Need to deal with plurals? Use &quot;__n&quot;</p>

<pre>  say __n(
      'One file has been deleted',
      'All files have been deleted',
      $num_files,
  );
</pre>
<p>And then you can mix variables with plurals with &quot;__nx&quot;:</p>

<pre>  say __nx(
      'One file has been deleted.',
      '{count} files have been deleted.',
      $num_files,
      count =&gt; $num_files,
  );
</pre>
<p>Pretty simple, right? Get to know these functions, and just make it a habit to use them in user-visible messages in your code. Even if you never expect to translate those messages, just by doing this you make it easier for someone else to come along and start translating for you.</p> <h3>The setup</h3>
<p>Now you've internationalized your code. Great! What's next? Officially, nothing. If you never do anything else, your code will always emit the messages as written. You can ship it and things will work just as if you had never done any localization.</p>
<p>But what's the fun in that? Let's set things up so that translation catalogs will be built and distributed once they're written. Add these lines to your <i>dist.ini</i>:</p>

<pre>  [ShareDir]
  [LocaleTextDomain]
</pre>
<p>There are actually quite a few attributes you can set here to tell the plugin where to find language files and where to put them. For example, if you used a domain different from your distribution name, e.g.,</p>

<pre>  use Locale::TextDomain 'com.example.My-GreatApp';
</pre>
<p>Then you would need to set the &quot;textdomain&quot; attribute so that the &quot;LocaleTextDomain&quot; plugin does the right thing with the language files:</p>

<pre>  [LocaleTextDomain]
  textdomain = com.example.My-GreatApp
</pre>
<p>Consult the &quot;LocaleTextDomain&quot; configuration docs for details on all available attributes.</p>
<p><b>(Prior to Locale::TextDomain v1.21, there was no </b><b>&quot;ShareDir&quot;</b><b> support. If</b> <b>you're unfortunate to be stuck with one of these earlier versions, you'll need</b> <b>to set the </b><b>&quot;share_dir&quot;</b><b> attribute to </b><b>&quot;lib&quot;</b><b> instead of the default value,</b> <b></b><b>&quot;share&quot;</b><b>. If you use Module::Build, you'll also need a subclass to do the</b> <b>right thing with the catalog files; see</b> <b>&quot;Installation&quot; in Dist::Zilla::Plugin::LocaleTextDomain for details.)</b></p>
<p>What does including the plugin do? Mostly nothing. You might see this line from &quot;dzil build&quot;, though:</p>

<pre>  [LocaleTextDomain] Skipping language compilation: directory po does not exist
</pre>
<p>Now at least you know it was looking for something to compile for distribution. Let's give it something to find.</p> <h3>Initialize languages</h3>
<p>To add translation files, use the &quot;msg-init&quot; command:</p>

<pre>  &gt; dzil msg-init de
  Created po/de.po.
</pre>
<p>At this point, the gettext &lt;http://www.gnu.org/software/gettext/&gt; utilities will need to be installed and visible in your path, or else you'll get errors.</p>
<p>This command scans all of the Perl modules gathered by Dist::Zilla and initializes a German translation file, named <i>po/de.po</i>. This file is now ready for your German-speaking public to start translating. Check it into your source code repository so they can find it. Create as many language files as you like:</p>

<pre>  &gt; dzil msg-init fr ja.JIS en_US.UTF-8
  Created po/fr.po.
  Created po/ja.po.
  Created po/en_US.po.
</pre>
<p>As you can see, each language results in the generation of the appropriate file in the <i>po</i> directory, sans encoding (i.e., no <i>.UTF-8</i> in the &quot;en_US&quot; file name).</p>
<p>Now let your translators go wild with all the languages they speak, as well as the regional dialects. (Don't forget to colour your code with &quot;en_UK&quot; translations!)</p>
<p>Once you have translations and they're committed to your repository, when you build your distribution, the language files will automatically be compiled into binary catalogs. You'll see this line output from &quot;dzil build&quot;:</p>

<pre>  [LocaleTextDomain] Compiling language files in po
  po/fr.po: 10 translated messages, 1 fuzzy translation, 0 untranslated messages.
  po/ja.po: 10 translated messages, 1 fuzzy translation, 0 untranslated messages.
  po/en_US.po: 10 translated messages, 1 fuzzy translation, 0 untranslated messages.
</pre>
<p>You'll then find the catalogs in the shared directory of your distribution:</p>

<pre>  &gt; find My-GreatApp-0.01/share -type f
  My-GreatApp-0.01/share/LocaleData/de/LC_MESSAGES/My-GreatApp.mo
  My-GreatApp-0.01/share/LocaleData/en_US/LC_MESSAGES/My-GreatApp.mo
  My-GreatApp-0.01/share/LocaleData/ja/LC_MESSAGES/My-GreatApp.mo
</pre>
<p>These binary catalogs will be installed as part of the distribution just where &quot;Locale::TextDomain&quot; can find them.</p>
<p>Here's an optional tweak: add this line to your &quot;MANIFEST.SKIP&quot;:</p>

<pre>  ^po/
</pre>
<p>This prevents the <i>po</i> directory and its contents from being included in the distribution. Sure, you can include them if you like, but they're not required for the running of your app; the generated binary catalog files are all you need. Might as well leave out the translation files.</p> <h3>But I'm a Translator</h3>
<p>Not a developer, but want to translate a project? I've written this special section just for you.</p>
<p>Translating your language is relatively straight-forward. First, make sure that the translation file is up-to-date. Say you're translating into French; use the &quot;msg-merge&quot; command to update the translation file:</p>

<pre>  &gt; dzil msg-merge po/fr.po
  [LocaleTextDomain] Merging gettext strings into po/fr.po
</pre>
<p>If you get an error about it not existing, use the &quot;msg-init&quot; command to create it:</p>

<pre>  &gt; dzil msg-init fr
  [LocaleTextDomain] Created po/fr.po.
</pre>
<p>Now edit <i>po/fr.po</i>. You can use a tool such as Poedit &lt;http://www.poedit.net&gt; or Emacs &lt;https://www.gnu.org/software/gettext/manual/html_node/PO-Mode.html&gt; to make it easier. As you work, you can use the &quot;msg-compile&quot; command to make sure that you're translation file is error-free:</p>

<pre>  &gt; dzil msg-compile po/fr.po
  [LocaleTextDomain] po/fr.po: 195 translated messages.
</pre>
<p>This command compiles a catalog file into the <i>LocaleData</i> subdirectory of the current directory (or directory of your choice via the &quot;--dest-dir&quot; option), so that you can even run the app with the compiled catalog to make sure things look the way you think they ought to. Just set the $LANGUAGE environment variable and make sure that Perl includes the current directory in its path, something like:</p>

<pre>  LANGUAGE=fr perl -I . bin/myapp.pl
</pre>
<p>Consult the developer for help with this bit, as how apps run varies between projects.</p> <h3>Mergers and acquisitions</h3>
<p>You've got translation files and helpful translators given them a workover. What happens when you change your code, add new messages, or modify existing ones? The translation files need to periodically be updated with those changes, so that your translators can deal with them. We got you covered with the &quot;msg-merge&quot; command:</p>

<pre>  &gt; dzil msg-merge
  extracting gettext strings
  Merging gettext strings into po/de.po
  Merging gettext strings into po/en_US.po
  Merging gettext strings into po/ja.po
</pre>
<p>This will scan your module files again and update all of the translation files with any changes. Old messages will be commented-out and new ones added. Just commit the changes to your repository and notify the translation army that they've got more work to do.</p>
<p>If for some reason you need to update only a subset of language files, you can simply list them on the command-line:</p>

<pre>  &gt; dzil msg-merge po/de.po po/en_US.po
  Merging gettext strings into po/de.po
  Merging gettext strings into po/en_US.po
</pre> <h3>What's the scan, man</h3>
<p>Both the &quot;msg-init&quot; and &quot;msg-merge&quot; commands depend on a translation template file to create and merge language files. Thus far, this has been invisible: they will create a temporary template file to do their work, and then delete it when they're done.</p>
<p>However, it's common to also store the template file in your repository and to manage it directly, rather than implicitly. If you'd like to do this, the &quot;msg-scan&quot; command will scan the Perl module files gathered by Dist::Zilla and make it for you:</p>

<pre>  &gt; dzil msg-scan
  extracting gettext strings into po/My-GreatApp.pot
</pre>
<p>The resulting <i>.pot</i> file will then be used by &quot;msg-init&quot; and &quot;msg-merge&quot; rather than scanning your code all over again. This actually then makes &quot;msg-merge&quot; a two-step process: You need to update the template before merging. Updating the template is done by exactly the same command, &quot;msg-scan&quot;:</p>

<pre>  &gt; dzil msg-scan
  extracting gettext strings into po/My-GreatApp.pot
  &gt; dzil msg-merge
  Merging gettext strings into po/de.po
  Merging gettext strings into po/en_US.po
  Merging gettext strings into po/ja.po
</pre> <h3>Ship It!</h3>
<p>And that's all there is to it. Go forth and localize and internationalize your Perl apps!</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
