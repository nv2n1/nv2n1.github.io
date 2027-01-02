---
title: "App::Cme::Command::run(3)"
name: "app-cme-command-run"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-run/"
description: "App::Cme::Command::run – Run a cme script"
---

<p>App::Cme::Command::run – Run a cme script</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat ~/.cme/scripts/remove-mia
 doc: remove mia from Uploaders. Require mia parameter
 # declare app to configure
 app: dpkg
 # specify one or more instructions
 load: ! control source Uploaders:-~/$mia$/
 # commit the modifications with a message (git only)
 commit: remove MIA dev $mia
 $ cme run remove-mia -arg mia=longgone@d3bian.org
 # cme run can also use environment variables
 $ cat ~/.cme/scripts/add-me-to-uploaders
 app: dpkg-control
 load: source Uploaders:.push("$DEBFULLNAME &lt;$DEBEMAIL&gt;")
 $ cme run add-me-to-uploaders
 Reading package lists... Done
 Building dependency tree
 Reading state information... Done
 Changes applied to dpkg-control configuration:
 - source Uploaders:3: '&lt;undef&gt;' -&gt; 'Dominique Dumont &lt;dod@debian.org&gt;'
 # show the script documentation
 $ cme run remove-mia -doc
 remove mia from Uploaders. require mia parameter
 # list scripts
 $ cme run -list
 Available scripts:
 - update-copyright
 - add-me-to-uploaders
 # mass modification
 $ cme run add-me-to-uploaders --foreach "raku-log raku-zef"
 # similar result
 $ echo "raku-*" | cme run add-me-to-uploaders --foreach -</code></pre><h2>DESCRIPTION</h2>
<p>Run a script written for &quot;cme&quot;</p>
<p>A script passed by name is searched in &quot;~/.cme/scripts&quot;, &quot;/etc/cme/scripts&quot; or &quot;/usr/share/perl5/Config/Model/scripts&quot;. E.g. with &quot;cme run foo&quot;, &quot;cme&quot; loads either &quot;~/.cme/scripts/foo&quot;, &quot;/etc/cme/scripts/foo&quot; or &quot;/usr/share/perl5/Config/Model/scripts/foo&quot;</p>
<p>No search is done if the script is passed with a path (e.g. &quot;cme run ./foo&quot;)</p>
<p>&quot;cme run&quot; accepts scripts written with different syntaxes:</p>
<dl> 
<dt>cme DSL</dt> 
<dd>For simple script, this DSL text specifies the target app, the doc, optional variables and a load string used by Config::Model::Loader or Perl code.</dd> 
<dt>YAML</dt> 
<dd>Like text above, but using Yaml syntax.</dd> 
<dt>Perl data structure</dt> 
<dd>Writing Perl code in a text file or in a YAML field can be painful as Perl syntax is not highlighted. With a Perl data structure, a cme script specifies the target app, the doc, optional variables, and a perl subroutine (see below).</dd> 
<dt>plain Perl script</dt> 
<dd>&quot;cme run&quot; can also run plain Perl script. This is syntactic sugar to avoid polluting global namespace, i.e. there's no need to store a script using cme function in &quot;/usr/local/bin/&quot;. Note that the script must begin with the usual shebang line (&quot;#!&quot;) and be executable. <p>To help management with &quot;cme run&quot;, comment lines beginning with &quot;##&quot; are shown as doc (with &quot;cme run xxx --doc&quot;), comment line beginning with &quot;# app:&quot; indicates the app shown by &quot;cme run --list&quot; command.</p> </dd>
</dl>
<p>When run, this script:</p>
<ul> <li>opens the configuration file of &quot;app&quot;</li> <li>applies the modifications specified with &quot;load&quot; instructions or the Perl code.</li> <li>save the configuration files</li> <li>commits the result if &quot;commit&quot; is specified (either in script or on command line).</li>
</ul>
<p>See App::Cme::Command::run for details.</p> <h2>Syntax of text format</h2>
<p>The script accepts instructions in the form:</p>

<pre> key: value
</pre>
<p>The key line can be repeated when needed.</p>
<p>Multi line values can also be:</p>

<pre> --- key
 multi line value
 ---
</pre>
<p>The script accepts the following instructions:</p>
<dl> 
<dt>app</dt> 
<dd>Specify the target application. Must be one of the application listed by &quot;cme list&quot; command. Mandatory. Only one &quot;app&quot; instruction is allowed.</dd> 
<dt>default</dt> 
<dd>Specify default values that can be used in &quot;load&quot; or &quot;var&quot; sections. <p>For instance:</p>  <pre> default: name=foobar
    </pre> </dd> 
<dt>var</dt> 
<dd>Use Perl code to specify variables usable in this script. The Perl code must store data in %var hash. For instance:  <pre>    var: my @l = localtime; $var{year} =  $l[5]+1900;
    </pre> <p>The hash %args contains the variables passed with the &quot;-arg&quot; option. Reading a value from %args which is not set by user triggers a missing option error. Use &quot;exists&quot; if you need to test if a argument was set by user:</p>  <pre>    var: $var{foo} = exists $args{bar} ? $args{bar} : 'default' # good
    var: $var{foo} = $args{bar} || 'default' # triggers a &quot;missing arg&quot; error
    </pre> </dd> 
<dt>load</dt> 
<dd>Specify the modifications to apply using a string as specified in Config::Model::Loader. This string can contain variable (e.g. $foo) which are replaced by command argument (e.g. &quot;-arg foo=bar&quot;) or by a variable set in var: line (e.g. $var{foo} as set above) or by an environment variable (e.g. $ENV{foo})</dd> 
<dt>code</dt> 
<dd>Specify Perl code to run. See &quot;code section&quot; for details.</dd> 
<dt>commit</dt> 
<dd>Specify that the change must be committed with the passed commit message. When this option is used, &quot;cme&quot; stashes and restores all modifications if used on a non-clean workspace. This option works only with git. <p>Strings like &quot;{{ load path }}&quot; are substituted with a value extracted from configuration tree with the specified load path. See Config::Model::Loader for a valid load path.</p> <p>For example, this specification:</p>  <pre>    load: source Standards-Version=&quot;4.7.0&quot;
    commit: declare compliance with policy {{source Standards-Version}}
    </pre> <p>yields this commit message:</p>  <pre>    declare compliance with policy 4.7.0
    </pre> <p>String like $some_value are with substituted with a value coming from an environment variable, a script argument or a value defined as a &quot;var&quot; line.</p> <p>For example, this specification:</p>  <pre>  var: $var{close_str} = defined $args{closes} ? &quot; (Closes: #$args{closes})&quot; : &quot;&quot;
  commit: set $DEBEMAIL as Maintainer$close_str
    </pre> <p>invoked with argument &quot;-arg closes=1234&quot;, yields this commit message:</p>  <pre>  set dod@example.com as Maintainer (Closes: #1234)
    </pre> </dd>
</dl>
<p>All instructions can use variables like $stuff whose value can be specified with &quot;-arg&quot; options, with a Perl variable (from &quot;var:&quot; section explained above) or with an environment variable:</p>
<p>For instance:</p>

<pre>  cme run -arg var1=foo -arg var2=bar
</pre>
<p>transforms the instruction:</p>

<pre>  load: ! a=$var1 b=$var2
</pre>
<p>in</p>

<pre>  load: ! a=foo b=bar
</pre> <h3>Example</h3>
<p>Here's an example from libconfig-model-dpkg-perl scripts &lt;https://salsa.debian.org/perl-team/modules/packages/libconfig-model-dpkg-perl/-/blob/master/lib/Config/Model/scripts/add-me-to-uploaders&gt;:</p>

<pre>  doc: add myself to Uploaders
  app: dpkg-control
  load: source Uploaders:.insort(&quot;$DEBFULLNAME &lt;$DEBEMAIL&gt;&quot;)
  commit: add $DEBEMAIL to Uploaders
</pre>
<p>You can find other examples on script directory of libconfig-model-dpkg-perl &lt;https://salsa.debian.org/perl-team/modules/packages/libconfig-model-dpkg-perl/-/blob/master/lib/Config/Model/scripts/&gt;</p> <h3>Code section</h3>
<p>The code section can contain variable (e.g. $foo) which are replaced by command argument (e.g. &quot;-arg foo=bar&quot;) or by a variable set in var: line (e.g. $var{foo} as set above).</p>
<p>When evaluated the following variables are also set:</p>
<dl> 
<dt>$root</dt> 
<dd>Root node of the configuration (See Config::Model::Node)</dd> 
<dt>$inst</dt> 
<dd>Configuration instance (See Config::Model::Instance)</dd> 
<dt>$commit_msg</dt> 
<dd>Message used to commit the modification.</dd>
</dl>
<p>Since the code is run in an &quot;eval&quot;, other variables are available (like $self) to shoot yourself in the foot.</p>
<p>For example:</p>

<pre> app:  popcon
 ---code
 $root-&gt;fetch_element('MY_HOSTID')-&gt;store($to_store);
 ---
</pre> <h2>Syntax of YAML format</h2>
<p>This format is intented for people not wanting to user the text format above. It supports the same parameters as the text format.</p>
<p>When using &quot;!&quot; and &quot;$&quot; characters in a string, using YAML block scalar is probably easier.</p>
<p>For instance:</p>

<pre> # Format: YAML
 ---
 app: popcon
 default:
   defname: foobar
 var: |-
   $var{name} = $args{defname}
 load: |-
   ! MY_HOSTID=$name
</pre> <h2>Syntax of Perl format</h2>
<p>This format is intended for more complex script where using &quot;load&quot; instructions is not enough.</p>
<p>This script must then begin with &quot;# Format: perl&quot; and specifies a hash. For instance:</p>

<pre> # Format: perl
 {
      app =&gt; 'popcon', # mandatory
      doc =&gt; &quot;Use --arg to_store=a_value to store a_value in MY_HOSTID',
      commit =&gt; &quot;control: update Vcs-Browser and Vcs-Git&quot;
      sub =&gt; sub ($root, $arg) { $root-&gt;fetch_element('MY_HOSTID')-&gt;store($arg-&gt;{to_store}); }
 }
</pre>
<p>$root is the root if the configuration tree (See Config::Model::Node). $arg is a hash containing the arguments passed to &quot;cme run&quot; with &quot;-arg&quot; options.</p>
<p>The &quot;sub&quot; parameter value must be a sub ref. Its parameters are $root (a Config::Model::Node object containing the root of the configuration tree) and $arg (a hash ref containing the keys and values passed to &quot;cme run&quot; with &quot;--arg&quot; options).</p>
<p>Note that this format does not support &quot;var&quot;, &quot;default&quot; and &quot;load&quot; parameters as you can easily achieve the same result with Perl code.</p> <h2>Options</h2> <h3>list</h3>
<p>List available scripts and exits.</p> <h3>arg</h3>
<p>Arguments for the cme scripts which are used to substitute variables.</p> <h3>doc</h3>
<p>Show the script documentation. (Note that &quot;--help&quot; options show the documentation of &quot;cme run&quot; command)</p> <h3>cat</h3>
<p>Pop the hood and show the content of the script.</p> <h3>commit</h3>
<p>Like the commit instruction in script. Specify that the change must be committed with the passed commit message.</p> <h3>no-commit</h3>
<p>Don't commit to git (even if the above option is set)</p> <h3>foreach</h3>
<p>Apply the script in specific directories. This option is available only when dealing with application (See the list returned by &quot;cme list&quot;).</p>
<p>For instance, if your directory contains several Debian packages and you want to apply the same modification to all packages, you can run something like:</p>

<pre>   cme run add-me-to-uploaders --foreach &quot;raku-log raku-zef&quot;
</pre>
<p>or use &quot;STDIN&quot; to send the package directories:</p>

<pre>   ls &quot;raku-*&quot; | cme run add-me-to-uploaders --foreach -
</pre> <h3>verbose</h3>
<p>Show effect of the modify instructions.</p> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>Examples</h2> <h3>update copyright years in &quot;debian/copyright&quot;</h3>
<pre> $ cme run update-copyright -cat
 app: dpkg-copyright
 load: Files:~ Copyright=~&quot;s/2016,?\s+$name/2017, $name/g&quot;
 commit: updated copyright year of $name
 $ cme run update-copyright -arg &quot;name=Dominique Dumont&quot;
 cme: using Dpkg::Copyright model
 Changes applied to dpkg-copyright configuration:
 - Files:&quot;*&quot; Copyright: '2005-2016, Dominique Dumont &lt;dod@debian.org&gt;' -&gt; '2005-2017, Dominique Dumont &lt;dod@debian.org&gt;'
 - Files:&quot;lib/Dpkg/Copyright/Scanner.pm&quot; Copyright:
 @@ -1,2 +1,2 @@
 -2014-2016, Dominique Dumont &lt;dod@debian.org&gt;
 +2014-2017, Dominique Dumont &lt;dod@debian.org&gt;
   2005-2012, Jonas Smedegaard &lt;dr@jones.dk&gt;
 [master ac2e6410] updated copyright year of Dominique Dumont
  1 file changed, 2 insertions(+), 2 deletions(-)
</pre> <h3>update VcsGit in debian/control</h3>
<pre> $ cme run set-vcs-git  -cat
 doc: update control Vcs-Browser and Vcs-git from git remote value
 doc: parameters: remote (default is origin)
 doc:
 doc: example:
 doc:  cme run set-vcs-git
 doc:  cme run set-vcs-git -arg remote=debian
 
 app: dpkg-control
 default: remote: origin
 
 var: chomp ( $var{url} = `git remote get-url $args{remote}` ) ;
 var: $var{url} =~ s!^git@!https://!;
 var: $var{url} =~ s!(https?://[\w.]+):!$1/!;
 var: $var{browser} = $var{url};
 var: $var{browser} =~ s/.git$//;
 
 load: ! source Vcs-Browser=&quot;$browser&quot; Vcs-Git=&quot;$url&quot;
 commit: control: update Vcs-Browser and Vcs-Git
</pre>
<p>This script can also be written using multi line instructions:</p>

<pre> $ cme run set-vcs-git  -cat
 --- doc
 update control Vcs-Browser and Vcs-git from git remote value
 parameters: remote (default is origin)
 
 example:
  cme run set-vcs-git
  cme run set-vcs-git -arg remote=debian
 ---
 
 app: dpkg-control
 default: remote: origin
 
 --- var
 chomp ( $var{url} = `git remote get-url $args{remote}` ) ;
 $var{url} =~ s!^git@!https://!;
 $var{url} =~ s!(https?://[\w.]+):!$1/!;
 $var{browser} = $var{url};
 $var{browser} =~ s/.git$//;
 ---
 
 load: ! source Vcs-Browser=&quot;$browser&quot; Vcs-Git=&quot;$url&quot;
 commit: control: update Vcs-Browser and Vcs-Git
</pre> <h3>personal scripts</h3>
<p>You may create your own scripts in &quot;~/.cme/scripts&quot;. Here's an example:</p>

<pre> $ cat ~/.cme/scripts/set-any-arch
 app: dpkg-control
 load: binary:~&quot;.*&quot; Architecture=any
</pre> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
