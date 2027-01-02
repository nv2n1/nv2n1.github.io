---
title: "MooX::Options(3)"
name: "moox-options"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-options/"
description: "MooX::Options – Explicit Options eXtension for Object Class"
---

<p>MooX::Options – Explicit Options eXtension for Object Class</p> <h2>SYNOPSIS</h2>
<p>In myOptions.pm :</p><pre><code>  package myOptions;
  use Moo;
  use MooX::Options;
  option 'show_this_file' =&gt; (
      is =&gt; 'ro',
      format =&gt; 's',
      required =&gt; 1,
      doc =&gt; 'the file to display'
  );
  1;</code></pre><p>In myTool.pl :</p><pre><code>  use myOptions;
  use Path::Class;
  my $opt = myOptions-&gt;new_with_options;
  print "Content of the file : ",
       file($opt-&gt;show_this_file)-&gt;slurp;</code></pre><p>To use it :</p><pre><code>  perl myTool.pl --show_this_file=myFile.txt
  Content of the file: myFile content</code></pre><p>The help message :</p><pre><code>  perl myTool.pl --help
  USAGE: myTool.pl [-h] [long options...]
      --show_this_file: String
          the file to display
      -h --help:
          show this help message
      --man:
          show the manual</code></pre><p>The usage message :</p><pre><code>  perl myTool.pl --usage
  USAGE: myTool.pl [ --show_this_file=String ] [ --usage ] [ --help ] [ --man ]</code></pre><p>The manual :</p><pre><code>  perl myTool.pl --man</code></pre><h2>DESCRIPTION</h2>
<p>Create a command line tool with your Moo, Moose objects.</p>
<p>Everything is explicit. You have an &quot;option&quot; keyword to replace the usual &quot;has&quot; to explicitly use your attribute into the command line.</p>
<p>The &quot;option&quot; keyword takes additional parameters and uses Getopt::Long::Descriptive to generate a command line tool.</p> <h2>IMPORTANT CHANGES IN 4.100</h2> <h3>Enhancing existing attributes</h3>
<p>One can now convert an existing attribute into an option for obvious reasons.</p>

<pre>  package CommonRole;
  use Moo::Role;
  has attr =&gt; (is =&gt; &quot;ro&quot;, ...);
  sub common_logic { ... }
  1;
  package Suitable::Cmd::CLI;
  use Moo;
  use MooX::Cmd;
  use MooX::Options;
  with &quot;CommonRole&quot;;
  option '+attr' =&gt; (format =&gt; 's', repeatable =&gt; 1);
  sub execute { shift-&gt;common_logic }
  1;
  package Suitable::Web::Request::Handler;
  use Moo;
  with &quot;CommonRole&quot;;
  sub all_suits { shift-&gt;common_logic }
  1;
  package Suitable::Web;
  use Dancer2;
  use Suitable::Web::Request::Handler;
  set serializer =&gt; &quot;JSON&quot;;
  get '/suits' =&gt; sub {
      $my $reqh = Suitable::Web::Request::Handler-&gt;new( attr =&gt; config-&gt;{suit_attr} );
      $reqh-&gt;all_suits;
  };
  dance;
  1;
</pre>
<p>Of course there more ways to to it, Jedi or Catalyst shall be fine, either.</p> <h3>Rename negativable into negatable</h3>
<p>Since users stated that &quot;negativable&quot; is not a reasonable word, the flag is renamed into negatable. Those who will 2020 continue use negativable might or might not be warned about soon depreciation.</p> <h3>Replace Locale::TextDomain by MooX::Locale::Passthrough</h3>
<p>Locale::TextDomain is broken (technically and functionally) and causes a lot of people to avoid &quot;MooX::Options&quot; or hack around. Both is unintened.</p>
<p>So introduce MooX::Locale::Passthrough to allow any vendor to add reasonable localization, eg. by composing MooX::Locale::TextDomain::OO into it's solution and initialize the localization in a reasonable way.</p> <h3>Make lazy loaded features optional</h3>
<p>Since some features aren't used on a regular basis, their dependencies have been downgraded to &quot;recommended&quot; or &quot;suggested&quot;. The optional features are:</p>
<dl> 
<dt>autosplit</dt> 
<dd>This feature allowes one to split option arguments at a defined character and always return an array (implicit flag &quot;repeatable&quot;).  <pre>  option &quot;search_path&quot; =&gt; ( is =&gt; &quot;ro&quot;, required =&gt; 1, autosplit =&gt; &quot;:&quot;, format =&gt; &quot;s&quot; );
    </pre> <p>However, this feature requires following modules are provided:</p> </dd>
</dl> <ul> <li>Data::Record</li> <li>Regexp::Common</li>
</ul> 
<dl> 
<dt>json format</dt> 
<dd>This feature allowes one to invoke a script like  <pre>  $ my-tool --json-attr '{ &quot;gem&quot;: &quot;sapphire&quot;, &quot;color&quot;: &quot;blue&quot; }'
    </pre> <p>It might be a reasonable enhancement to <i>handles</i>.</p> <p>Handling JSON formatted arguments requires any of those modules are loded:</p> </dd>
</dl> <ul> <li>JSON::MaybeXS</li> <li>JSON::PP (in Core since 5.14).</li>
</ul>  <h3>Decouple autorange and autosplit</h3>
<p>Until 4.023, any option which had autorange enabled got autosplit enabled, too. Since autosplit might not work correctly and for a reasonable amount of users the fact of</p>

<pre>  $ my-tool --range 1..5
</pre>
<p>is all they desire, autosplit will enabled only when the dependencies of autosplit are fulfilled.</p> <h2>IMPORTED METHODS</h2>
<p>The list of the methods automatically imported into your class.</p> <h3>new_with_options</h3>
<p>It will parse your command line params and your inline params, validate and call the &quot;new&quot; method.</p>

<pre>  myTool --str=ko
  t-&gt;new_with_options()-&gt;str # ko
  t-&gt;new_with_options(str =&gt; 'ok')-&gt;str #ok
</pre> <h3>option</h3>
<p>The &quot;option&quot; keyword replaces the &quot;has&quot; method and adds support for special options for the command line only.</p>
<p>See &quot;OPTION PARAMETERS&quot; for the documentation.</p> <h3>options_usage | --help</h3>
<p>It displays the usage message and returns the exit code.</p>

<pre>  my $t = t-&gt;new_with_options();
  my $exit_code = 1;
  my $pre_message = &quot;str is not valid&quot;;
  $t-&gt;options_usage($exit_code, $pre_message);
</pre>
<p>This method is also automatically fired if the command option &quot;--help&quot; is passed.</p>

<pre>  myTool --help
</pre> <h3>options_man | --man</h3>
<p>It displays the manual.</p>

<pre>  my $t = t-&gt;new_with_options();
  $t-&gt;options_man();
</pre>
<p>This is automatically fired if the command option &quot;--man&quot; is passed.</p>

<pre>  myTool --man
</pre> <h3>options_short_usage | --usage</h3>
<p>It displays a short version of the help message.</p>

<pre>  my $t = t-&gt;new_with_options();
  $t-&gt;options_short_usage($exit_code);
</pre>
<p>This is automatically fired if the command option &quot;--usage&quot; is passed.</p>

<pre>  myTool --usage
</pre> <h2>IMPORT PARAMETERS</h2>
<p>The list of parameters supported by MooX::Options.</p> <h3>flavour</h3>
<p>Passes extra arguments for Getopt::Long::Descriptive. It is useful if you want to configure Getopt::Long.</p>

<pre>  use MooX::Options flavour =&gt; [qw( pass_through )];
</pre>
<p>Any flavour is passed to Getopt::Long as a configuration, check the doc to see what is possible.</p> <h3>protect_argv</h3>
<p>By default, @ARGV is protected. If you want to do something else on it, use this option and it will change the real @ARGV.</p>

<pre>  use MooX::Options protect_argv =&gt; 0;
</pre> <h3>skip_options</h3>
<p>If you have Role with options and you want to deactivate some of them, you can use this parameter. In that case, the &quot;option&quot; keyword will just work like an &quot;has&quot;.</p>

<pre>  use MooX::Options skip_options =&gt; [qw/multi/];
</pre> <h3>prefer_commandline</h3>
<p>By default, arguments passed to &quot;new_with_options&quot; have a higher priority than the command line options.</p>
<p>This parameter will give the command line an higher priority.</p>

<pre>  use MooX::Options prefer_commandline =&gt; 1;
</pre> <h3>with_config_from_file</h3>
<p>This parameter will load MooX::Options in your module. The config option will be used between the command line and parameters.</p>
<p>myTool :</p>

<pre>  use MooX::Options with_config_from_file =&gt; 1;
</pre>
<p>In /etc/myTool.json</p>

<pre>  {&quot;test&quot; : 1}
</pre> <h3>with_locale_textdomain_oo</h3>
<p>This Parameter will load MooX::Locale::TextDomain::OO into your module as well as into MooX::Options::Descriptive::Usage.</p>
<p>No further action is taken, no language is chosen - everything keep in control.</p>
<p>Please read Locale::TextDomain::OO carefully how to enable the desired translation setup accordingly.</p> <h2>usage_string</h2>
<p>This parameter is passed to <b>Getopt::Long::Descriptive::describe_options()</b> as the first parameter.</p>
<p>It is a &quot;sprintf&quot;-like string that is used in generating the first line of the usage message. It's a one-line summary of how the command is to be invoked. The default value is &quot;USAGE: %c %o&quot;.</p>
<p>%c will be replaced with what Getopt::Long::Descriptive thinks is the program name (it's computed from $0, see &quot;prog_name&quot;).</p>
<p>%o will be replaced with a list of the short options, as well as the text &quot;[long options...]&quot; if any have been defined.</p>
<p>The rest of the usage description can be used to summarize what arguments are expected to follow the program's options, and is entirely free-form.</p>
<p>Literal &quot;%&quot; characters will need to be written as &quot;%%&quot;, just like with &quot;sprintf&quot;.</p> <h3>spacer</h3>
<p>This indicate the char to use for spacer. Please only use 1 char otherwize the text will be too long.</p>
<p>The default char is &quot; &quot;.</p>

<pre>  use MooX::Options space =&gt; '+'
</pre>
<p>Then the &quot;spacer_before&quot; and &quot;spacer_after&quot; will use it for &quot;man&quot; and &quot;help&quot; message.</p>

<pre>  option 'x' =&gt; (is =&gt; 'ro', spacer_before =&gt; 1, spacer_after =&gt; 1);
</pre> <h2>OPTION PARAMETERS</h2>
<p>The keyword &quot;option&quot; extend the keyword &quot;has&quot; with specific parameters for the command line.</p> <h3>doc | documentation</h3>
<p>Documentation for the command line option.</p> <h3>long_doc</h3>
<p>Documentation for the man page. By default the &quot;doc&quot; parameter will be used.</p>
<p>See also Man parameters to get more examples how to build a nice man page.</p> <h3>required</h3>
<p>This attribute indicates that the parameter is mandatory. This attribute is not really used by MooX::Options but ensures that consistent error message will be displayed.</p> <h3>format</h3>
<p>Format of the params, same as Getopt::Long::Descriptive.</p>
<ul> <li>i : integer</li> <li>i@: array of integer</li> <li>s : string</li> <li>s@: array of string</li> <li>f : float value</li>
</ul>
<p>By default, it's a boolean value.</p>
<p>Take a look of available formats with Getopt::Long::Descriptive.</p>
<p>You need to understand that everything is explicit here. If you use Moose and your attribute has &quot;isa =&gt; 'Array[Int]'&quot;, that will <b>not</b> imply the format &quot;i@&quot;.</p> <h3>format json : special format support</h3>
<p>The parameter will be treated like a json string.</p>

<pre>  option 'hash' =&gt; (is =&gt; 'ro', json =&gt; 1);
</pre>
<p>You can also use the json format</p>

<pre>  option 'hash' =&gt; (is =&gt; 'ro', format =&gt; &quot;json&quot;);
  myTool --hash='{&quot;a&quot;:1,&quot;b&quot;:2}' # hash = { a =&gt; 1, b =&gt; 2 }
</pre> <h3>negatable</h3>
<p>It adds the negative version for the option.</p>

<pre>  option 'verbose' =&gt; (is =&gt; 'ro', negatable =&gt; 1);
  myTool --verbose    # verbose = 1
  myTool --no-verbose # verbose = 0
</pre>
<p>The former name of this flag, negativable, is discouraged - since it's not a word.</p> <h3>repeatable</h3>
<p>It appends to the &quot;format&quot; the array attribute &quot;@&quot;.</p>
<p>I advise to add a default value to your attribute to always have an array. Otherwise the default value will be an undefined value.</p>

<pre>  option foo =&gt; (is =&gt; 'rw', format =&gt; 's@', default =&gt; sub { [] });
  myTool --foo=&quot;abc&quot; --foo=&quot;def&quot; # foo = [&quot;abc&quot;, &quot;def&quot;]
</pre> <h3>autosplit</h3>
<p>For repeatable option, you can add the autosplit feature with your specific parameters.</p>

<pre>  option test =&gt; (is =&gt; 'ro', format =&gt; 'i@', default =&gt; sub {[]}, autosplit =&gt; ',');
  
  myTool --test=1 --test=2 # test = (1, 2)
  myTool --test=1,2,3      # test = (1, 2, 3)
</pre>
<p>It will also handle quoted params with the autosplit.</p>

<pre>  option testStr =&gt; (is =&gt; 'ro', format =&gt; 's@', default =&gt; sub {[]}, autosplit =&gt; ',');
  myTool --testStr='a,b,&quot;c,d&quot;,e,f' # testStr (&quot;a&quot;, &quot;b&quot;, &quot;c,d&quot;, &quot;e&quot;, &quot;f&quot;)
</pre> <h3>autorange</h3>
<p>For another repeatable option you can add the autorange feature with your specific parameters. This allows you to pass number ranges instead of passing each individual number.</p>

<pre>  option test =&gt; (is =&gt; 'ro', format =&gt; 'i@', default =&gt; sub {[]}, autorange =&gt; 1);
  
  myTool --test=1 --test=2 # test = (1, 2)
  myTool --test=1,2,3      # test = (1, 2, 3)
  myTool --test=1,2,3..6   # test = (1, 2, 3, 4, 5, 6)
</pre>
<p>It will also handle quoted params like &quot;autosplit&quot;, and will not rangify them.</p>

<pre>  option testStr =&gt; (is =&gt; 'ro', format =&gt; 's@', default =&gt; sub {[]}, autorange =&gt; 1);
  myTool --testStr='1,2,&quot;3,a,4&quot;,5' # testStr (1, 2, &quot;3,a,4&quot;, 5)
</pre>
<p>&quot;autosplit&quot; will be set to ',' if undefined. You may set &quot;autosplit&quot; to a different delimiter than ',' for your group separation, but the range operator '..' cannot be changed.</p>

<pre>  option testStr =&gt; (is =&gt; 'ro', format =&gt; 's@', default =&gt; sub {[]}, autorange =&gt; 1, autosplit =&gt; '-');
  myTool --testStr='1-2-3-5..7' # testStr (1, 2, 3, 5, 6, 7)
</pre> <h3>short</h3>
<p>Long option can also have short version or aliased.</p>

<pre>  option 'verbose' =&gt; (is =&gt; 'ro', short =&gt; 'v');
  myTool --verbose # verbose = 1
  myTool -v        # verbose = 1
  option 'account_id' =&gt; (is =&gt; 'ro', format =&gt; 'i', short =&gt; 'a|id');
  myTool --account_id=1
  myTool -a=1
  myTool --id=1
</pre>
<p>You can also use a shorter option without attribute :</p>

<pre>  option 'account_id' =&gt; (is =&gt; 'ro', format =&gt; 'i');
  myTool --acc=1
  myTool --account=1
</pre> <h3>order</h3>
<p>Specifies the order of the attribute. If you want to push some attributes at the end of the list. By default all options have an order set to 0, and options are sorted by their names.</p>

<pre>  option 'at_the_end' =&gt; (is =&gt; 'ro', order =&gt; 999);
</pre> <h3>hidden</h3>
<p>Hide option from doc but still an option you can use on command line.</p>

<pre>  option 'debug' =&gt; (is =&gt; 'ro', doc =&gt; 'hidden');
</pre>
<p>Or</p>

<pre>  option 'debug' =&gt; (is =&gt; 'ro', hidden =&gt; 1);
</pre> <h3>spacer_before, spacer_after</h3>
<p>Add spacer before or after or both the params</p>

<pre>  option 'myoption' =&gt; (is =&gt; 'ro', spacer_before =&gt; 1, spacer_after =&gt; 1);
</pre> <h2>COMPATIBILITY</h2> <h3>MooX::Options and Mo</h3>
<p>&quot;MooX::Options&quot; is implemented as a frontend loader class and the real magic provided by a role composed into the caller by &quot;MooX::Options::import&quot;.</p>
<p>Since some required features (&quot;with&quot;, &quot;around&quot;) isn't provided by Mo, Class::Method::Modifiers must be loaded by any &quot;Mo&quot; class using &quot;MooX::Options&quot;, Role::Tiny::With is needed to <i>inject</i> the MooX::Options::Role and finally in the target package the private accessors to options_config and options_data are missing.</p>
<p>Concluding a reasonable support for Mo based classes is beyond the goal of this module. It's neither forbidden nor actively prevented, but won't be covered by any test nor actively supported.</p>
<p>If someome wants contribute guides how to use &quot;MooX::Options&quot; together with &quot;Mo&quot; or provide patches to solve this limitation - any support will granted.</p> <h2>ADDITIONAL MANUALS</h2>
<ul> <li>Man parameters</li> <li>Using namespace::clean</li> <li>Manage your tools with MooX::Cmd</li>
</ul> <h2>EXTERNAL EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Slide3D about MooX::Options &lt;http://perltalks.celogeek.com/slides/2012/08/moox-options-slide3d.html&gt;</dd>
</dl> <h2>Translation</h2>
<p>Translation is now supported.</p>
<p>Use the dzil command to update the pot and merge into the po files.</p>
<ul> <li>dzil msg-init <p>Create a new language po</p> </li> <li>dzil msg-scan <p>Scan and generate or update the pot file</p> </li> <li>dzil msg-merge <p>Update all languages using the pot file</p> </li>
</ul> <h3>THANKS</h3>
<dl> 
<dt>•</dt> 
<dd>sschober <p>For implementation and German translation.</p> </dd>
</dl> <h2>THANKS</h2>
<ul> <li>Matt S. Trout (mst) &lt;mst@shadowcat.co.uk&gt; <p>For his patience and advice.</p> </li> <li>Tomas Doran (t0m) &lt;bobtfish@bobtfish.net&gt; <p>To help me release the new version, and using it :)</p> </li> <li>Torsten Raudssus (Getty) <p>to use it a lot in DuckDuckGo &lt;http://duckduckgo.com&gt; (go to see MooX module also)</p> </li> <li>Jens Rehsack (REHSACK) <p>Use with PkgSrc &lt;http://www.pkgsrc.org/&gt;, and many really good idea (MooX::Cmd, MooX::Options, and more to come I'm sure)</p> </li> <li>All contributors <p>For improving and add more feature to MooX::Options</p> </li>
</ul> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::Options
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker (report bugs here) <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-Options&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-Options&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/MooX-Options&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-Options/&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>celogeek &lt;me@celogeek.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by celogeek &lt;me@celogeek.com&gt;.</p>
<p>This software is copyright (c) 2017 by Jens Rehsack.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
