---
title: "Log::Dispatch::Config(3)"
name: "log-dispatch-config"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-config/"
description: "Log::Dispatch::Config – Log4j for Perl"
---

<p>Log::Dispatch::Config – Log4j for Perl</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch::Config;
  Log::Dispatch::Config-&gt;configure('/path/to/log.conf');
  my $dispatcher = Log::Dispatch::Config-&gt;instance;
  $dispatcher-&gt;debug('this is debug message');
  $dispatcher-&gt;emergency('something *bad* happened!');
  # automatic reloading conf file, when modified
  Log::Dispatch::Config-&gt;configure_and_watch('/path/to/log.conf');
  # or if you write your own config parser:
  use Log::Dispatch::Configurator::XMLSimple;
  my $config = Log::Dispatch::Configurator::XMLSimple-&gt;new('log.xml');
  Log::Dispatch::Config-&gt;configure($config);</code></pre><h2>DESCRIPTION</h2>
<p>Log::Dispatch::Config is a subclass of Log::Dispatch and provides a way to configure Log::Dispatch object with configulation file (default, in AppConfig format). I mean, this is log4j for Perl, not with all API compatibility though.</p> <h2>METHOD</h2>
<p>This module has a class method &quot;configure&quot; which parses config file for later creation of the Log::Dispatch::Config singleton instance. (Actual construction of the object is done in the first &quot;instance&quot; call).</p>
<p>So, what you should do is call &quot;configure&quot; method once in somewhere (like &quot;startup.pl&quot; in mod_perl), then you can get configured dispatcher instance via &quot;Log::Dispatch::Config-&gt;instance&quot;.</p> <h2>CONFIGURATION</h2>
<p>Here is an example of the config file:</p>

<pre>  dispatchers = file screen
  file.class = Log::Dispatch::File
  file.min_level = debug
  file.filename = /path/to/log
  file.mode = append
  file.format = [%d] [%p] %m at %F line %L%n
  screen.class = Log::Dispatch::Screen
  screen.min_level = info
  screen.stderr = 1
  screen.format = %m
</pre>
<p>In this example, config file is written in AppConfig format. See Log::Dispatch::Configurator::AppConfig for details.</p>
<p>See &quot;PLUGGABLE CONFIGURATOR&quot; for other config parsing scheme.</p> <h3>GLOBAL PARAMETERS</h3>
<dl> 
<dt>dispatchers</dt> 
<dd> <pre>  dispatchers = file screen
    </pre> <p>&quot;dispatchers&quot; defines logger names, which will be split by spaces. If this parameter is unset, no logging is done.</p> </dd> 
<dt>format</dt> 
<dd> <pre>  format = [%d] [%p] %m at %F line %L%n
    </pre> <p>&quot;format&quot; defines log format. Possible conversions format are</p>  <pre>  %d    datetime string (ctime(3))
  %p    priority (debug, info, warning ...)
  %m    message string
  %F    filename
  %L    line number
  %P    package
  %n    newline (\n)
  %%    % itself
    </pre> <p>Note that datetime (%d) format is configurable by passing &quot;strftime&quot; fmt in braket after %d. (I know it looks quite messy, but its compatible with Java Log4j ;)</p>  <pre>  format = [%d{%Y%m%d}] %m  # datetime is now strftime &quot;%Y%m%d&quot;
    </pre> <p>If you have Time::Piece, this module uses its &quot;strftime&quot; implementation, otherwise POSIX.</p> <p>&quot;format&quot; defined here would apply to all the log messages to dispatchers. This parameter is <b>optional</b>.</p> <p>See &quot;CALLER STACK&quot; for details about package, line number and filename.</p> </dd>
</dl> <h3>PARAMETERS FOR EACH DISPATCHER</h3>
<p>Parameters for each dispatcher should be prefixed with &quot;name.&quot;, where &quot;name&quot; is the name of each one, defined in global &quot;dispatchers&quot; parameter.</p>
<p>You can also use &quot;.ini&quot; style grouping like:</p>

<pre>  [foo]
  class = Log::Dispatch::File
  min_level = debug
</pre>
<p>See Log::Dispatch::Configurator::AppConfig for details.</p>
<dl> 
<dt>class</dt> 
<dd> <pre>  screen.class = Log::Dispatch::Screen
    </pre> <p>&quot;class&quot; defines class name of Log::Dispatch subclasses. This parameter is <b>essential</b>.</p> </dd> 
<dt>format</dt> 
<dd> <pre>  screen.format = -- %m --
    </pre> <p>&quot;format&quot; defines log format which would be applied only to the dispatcher. Note that if you define global &quot;format&quot; also, %m is double formated (first global one, next each dispatcher one). This parameter is <b>optional</b>.</p> </dd> 
<dt>(others)</dt> 
<dd> <pre>  screen.min_level = info
  screen.stderr = 1
    </pre> <p>Other parameters would be passed to the each dispatcher construction. See Log::Dispatch::* manpage for the details.</p> </dd>
</dl> <h2>SINGLETON</h2>
<p>Declared &quot;instance&quot; method would make &quot;Log::Dispatch::Config&quot; class singleton, so multiple calls of &quot;instance&quot; will all result in returning same object.</p>

<pre>  my $one = Log::Dispatch::Config-&gt;instance;
  my $two = Log::Dispatch::Config-&gt;instance; # same as $one
</pre>
<p>See GoF Design Pattern book for Singleton Pattern.</p>
<p>But in practice, in persistent environment like mod_perl, lifetime of Singleton instance becomes sometimes messy. If you want to reload singleton object manually, call &quot;reload&quot; method.</p>

<pre>  Log::Dispatch::Config-&gt;reload;
</pre>
<p>And, if you want to reload object on the fly, as you edit &quot;log.conf&quot; or something like that, what you should do is to call &quot;configure_and_watch&quot; method on Log::Dispatch::Config instead of &quot;configure&quot;. Then &quot;instance&quot; call will check mtime of configuration file, and compares it with instanciation time of singleton object. If config file is newer than last instanciation, it will automatically reload object.</p> <h2>NAMESPACE COLLISION</h2>
<p>If you use Log::Dispatch::Config in multiple projects on the same perl interpreter (like mod_perl), namespace collision would be a problem. Bizzare thing will happen when you call &quot;Log::Dispatch::Config-&gt;configure&quot; multiple times with differenct argument.</p>
<p>In such cases, what you should do is to define your own logger class.</p>

<pre>  package My::Logger;
  use Log::Dispatch::Config;
  use base qw(Log::Dispatch::Config);
</pre>
<p>Or make wrapper for it. See POE::Component::Logger implementation by Matt Sergeant.</p> <h2>PLUGGABLE CONFIGURATOR</h2>
<p>If you pass filename to &quot;configure&quot; method call, this module handles the config file with AppConfig. You can change config parsing scheme by passing another pluggable configurator object.</p>
<p>Here is a way to declare new configurator class. The example below is hardwired version equivalent to the one above in &quot;CONFIGURATION&quot;.</p>
<ul> <li>Inherit from Log::Dispatch::Configurator.  <pre>  package Log::Dispatch::Configurator::Hardwired;
  use base qw(Log::Dispatch::Configurator);
    </pre> <p>Declare your own &quot;new&quot; constructor. Stub &quot;new&quot; method is defined in Configurator base class, but you want to put parsing method in your own constructor. In this example, we just bless reference. Note that your object should be blessed hash.</p>  <pre>  sub new { bless {}, shift }
    </pre> </li> <li>Implement two required object methods &quot;get_attrs_global&quot; and &quot;get_attrs&quot;. <p>&quot;get_attrs_global&quot; should return hash reference of global parameters. &quot;dispatchers&quot; should be an array reference of names of dispatchers.</p>  <pre>  sub get_attrs_global {
      my $self = shift;
      return {
          format =&gt; undef,
          dispatchers =&gt; [ qw(file screen) ],
      };
  }
    </pre> <p>&quot;get_attrs&quot; accepts name of a dispatcher and should return hash reference of parameters associated with the dispatcher.</p>  <pre>  sub get_attrs {
      my($self, $name) = @_;
      if ($name eq 'file') {
          return {
              class     =&gt; 'Log::Dispatch::File',
              min_level =&gt; 'debug',
              filename  =&gt; '/path/to/log',
              mode      =&gt; 'append',
              format  =&gt; '[%d] [%p] %m at %F line %L%n',
          };
      }
      elsif ($name eq 'screen') {
          return {
              class     =&gt; 'Log::Dispatch::Screen',
              min_level =&gt; 'info',
              stderr    =&gt; 1,
              format  =&gt; '%m',
          };
      }
      else {
          die &quot;invalid dispatcher name: $name&quot;;
      }
  }
    </pre> </li> <li>Implement optional &quot;needs_reload&quot; and &quot;reload&quot; methods. &quot;needs_reload&quot; should return boolean value if the object is stale and needs reloading itself. This method will be triggered when you configure logging object with &quot;configure_and_watch&quot; method. <p>Stub config file mtime based &quot;needs_reload&quot; method is declared in Log::Dispatch::Configurator, so if your config class is based on filesystem files, you do not need to reimplement this.</p> <p>If you do not need <i>singleton-ness</i> at all, always return true.</p>  <pre>  sub needs_reload { 1 }
    </pre> <p>&quot;reload&quot; method should redo parsing of the config file. Configurator base class has a stub null &quot;reload&quot; method, so you should better override it.</p> <p>See Log::Dispatch::Configurator::AppConfig source code for details.</p> </li> <li>That's all. Now you can plug your own configurator (Hardwired) into Log::Dispatch::Config. What you should do is to pass configurator object to &quot;configure&quot; method call instead of config file name.  <pre>  use Log::Dispatch::Config;
  use Log::Dispatch::Configurator::Hardwired;
  my $config = Log::Dispatch::Configurator::Hardwired-&gt;new;
  Log::Dispatch::Config-&gt;configure($config);
    </pre> </li>
</ul> <h2>CALLER STACK</h2>
<p>When you call logging method from your subroutines / methods, caller stack would increase and thus you can't see where the log really comes from.</p>

<pre>  package Logger;
  my $Logger = Log::Dispatch::Config-&gt;instance;
  sub logit {
      my($class, $level, $msg) = @_;
      $Logger-&gt;$level($msg);
  }
  package main;
  Logger-&gt;logit('debug', 'foobar');
</pre>
<p>You can adjust package variable $Log::Dispatch::Config::CallerDepth to increase the caller stack depth. The default value is 0.</p>

<pre>  sub logit {
      my($class, $level, $msg) = @_;
      local $Log::Dispatch::Config::CallerDepth = 1;
      $Logger-&gt;$level($msg);
  }
</pre>
<p>Note that your log caller's namespace should not match against &quot;/^Log::Dispatch/&quot;, which makes this module confusing.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt; with much help from Matt Sergeant &lt;matt@sergeant.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Log::Dispatch::Configurator::AppConfig, Log::Dispatch, AppConfig, POE::Component::Logger</p>
