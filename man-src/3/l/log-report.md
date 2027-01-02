---
title: "Log::Report(3)"
name: "log-report"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report/"
description: "Log::Report – report a problem, with exceptions and translation support"
---

<p>Log::Report – report a problem, with exceptions and translation support</p> <h2>INHERITANCE</h2>
<pre> Log::Report
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Invocation with 'mode' to get trace and verbose messages
  use Log::Report mode =&gt; 'DEBUG';
  # Usually invoked with a domain, which groups packages for translation
  use Log::Report 'my-domain', %options;
  # Interpolation syntax via String::Print
  # First step to translations, once you need it.
  print __x"my name is {name}", name =&gt; $n;  # print, so no exception
  print __"Hello World\n";      # no interpolation, optional translation
  print __x'Hello World';       # SYNTAX ERROR: quote is alternative for ::
  # Functions replacing die/warn/carp, casting exceptions but not message
  # objects and no translation support.
  error "oops";                 # exception like die(), no translation
  -f $config or panic "Help!";  # alert/error/fault/info/...more
  # Combined exception, interpolation, and optional translation
  error __x"Help!";             # __x() creates ::Message object
  error __x('gettext msgid', param =&gt; $value, ...)
      if $condition;
  # Also non fatal "exceptions" find their way to dispatchers
  info __x"started {pid}", pid =&gt; $$;   # translatable
  debug "$i was here!";         # you probably do not want to translate debug
  panic "arrghhh";              # like Carp::Confess
  # Many destinations for an exception message (may exist in parallel)
  dispatcher PERL =&gt; 'default', # see Log::Report::Dispatcher: use die/warn
    reasons =&gt; 'NOTICE-';       # this dispatcher is already present at start
  dispatcher SYSLOG =&gt; 'syslog' # also send to syslog,
    charset =&gt; 'iso-8859-1',    # explicit character conversions
    locale  =&gt; 'en_US';         # overrule user's locale
  dispatcher close =&gt; 'default' # stop default die/warn dispatcher
  # Fill-in values, like Locale::TextDomain and gettext
  # See Log::Report::Message section DETAILS
  fault __x"cannot allocate {size} bytes", size =&gt; $size;
  fault "cannot allocate $size bytes";     # no translation, ok
  fault __x"cannot allocate $size bytes";  # not translatable, wrong
  # Output (optionally with translation) depending on count
  # Leading and trailing whitespace stay magically outside translation
  # tables.  @files in scalar context.  Special parameter with _
  print __xn"found one file\n", "found {_count} files", @files;
  # Borrow from an other text-domain (see Log::Report::Message)
  print __x(+"errors in {line}", _domain =&gt; 'global', line =&gt; $line);
  # catch errors (implements hidden eval/die)
  try { error };
  if($@) {...}      # $@ isa Log::Report::Dispatcher::Try
  if(my $exception = $@-&gt;wasFatal)         # ::Exception object
  # Language translations at the output component
  # Translation management via Log::Report::Lexicon
  use POSIX::1003::Locale qw/setlocale LC_ALL/;
  setlocale(LC_ALL, 'nl_NL');
  info __"Hello World!";      # in Dutch, if translation table found
  # Exception classes, see Log::Report::Exception
  try { error __x"something", _tags =&gt; 'parsing,schema' };
  if($@-&gt;wasFatal-&gt;taggedWith('parsing')) ...</code></pre><h2>DESCRIPTION</h2>
<p>Get messages to users and logs. &quot;Log::Report&quot; combines three tasks which are closely related in one:</p>
<dl> 
<dt>1. logging (like Log::Log4Perl and syslog), and</dt> 
 
<dt>2. exceptions (like 'error' and 'info'), with</dt> 
 
<dt>3. translations (like &quot;gettext&quot; and Locale::TextDomain)</dt> 

</dl>
<p>You <b>do not need</b> to use this module for all three reasons: pick what you need now, maybe extend the usage later. Read more about how and why in the &quot;DETAILS&quot; section, below. Especially, you should <b>read</b> <b>about the REASON parameter</b>.</p>
<p>Also, you can study this module swiftly via the article published in the German Perl &quot;$foo-magazine&quot;. English version: &lt;https://perl.overmeer.net/log-report/papers/201306-PerlMagazine-article-en.html&gt;</p> <h2>FUNCTIONS</h2> <h3>Report production and configuration</h3>
<dl> 
<dt><b>dispatcher</b>( &lt;$type, $name, %options&gt;|&lt;$command, @names&gt; )</dt> 
<dd>The &quot;dispatcher&quot; function controls access to dispatchers: the back-ends which process messages, do the logging. Dispatchers are global entities, addressed by a symbolic $name. Please read Log::Report::Dispatcher as well. <p>The &quot;Log::Report&quot; suite has its own dispatcher types, but also connects to external dispatching frameworks. Each need some (minor) conversions, especially with respect to translation of REASONS of the reports into log-levels as the back-end understands.</p> <p>[1.10] When you open a dispatcher with a $name which is already in use, that existing dispatcher gets closed. Except when you have given an 'dispatcher &quot;do-not-reopen&quot;' earlier, in which case the first object stays alive, and the second attempt ignored. [1.11] The automatically created default dispatcher will get replaced, even when this option is given, by another dispatcher which is named 'default'.</p> <p>The %options are a mixture of parameters needed for the Log::Report dispatcher wrapper and the settings of the back-end. See Log::Report::Dispatcher, the documentation for the back-end specific wrappers, and the back-ends for more details.</p> <p>Implemented COMMANDs are &quot;close&quot;, &quot;find&quot;, &quot;list&quot;, &quot;disable&quot;, &quot;enable&quot;, &quot;mode&quot;, &quot;filter&quot;, &quot;needs&quot;, &quot;active-try&quot;, and &quot;do-not-reopen&quot;.</p> <p>Most commands are followed by a LIST of dispatcher @names to be addressed. For &quot;mode&quot; see section &quot;Run modes&quot;; it requires a MODE argument before the LIST of NAMEs. Non-existing names will be ignored. When &quot;ALL&quot; is specified, then all existing dispatchers will get addressed. For &quot;filter&quot; see &quot;Filters&quot; in Log::Report::Dispatcher; it requires a CODE reference before the @names of the dispatchers which will have the it applied (defaults to all).</p> <p>With &quot;needs&quot;, you only provide a REASON: it will return the list of dispatchers which need to be called in case of a message with the REASON is triggered. The &quot;active-try&quot; [1.09] returns the closest surrounding exception catcher, a Log::Report::Dispatcher::Try object.</p> <p>For both the creation as COMMANDs version of this method, all objects involved are returned as LIST, non-existing ones skipped. In SCALAR context with only one name, the one object is returned.</p> <p>» example: play with dispatchers</p>  <pre>  dispatcher Log::Dispatcher::File =&gt; mylog =&gt;,
    accept   =&gt; 'MISTAKE-',    # for wrapper
    locale   =&gt; 'pt_BR',       # other language
    filename =&gt; 'logfile';     # for back-end
  dispatcher close =&gt; 'mylog';  # cleanup
  my $obj = dispatcher find =&gt; 'mylog';
  my @obj = dispatcher 'list';
  dispatcher disable =&gt; 'syslog';
  dispatcher enable =&gt; 'mylog', 'syslog'; # more at a time
  dispatcher mode =&gt; 'DEBUG', 'mylog';
  dispatcher mode =&gt; 'DEBUG', 'ALL';
  my $catcher = dispatcher 'active-try';
  dispatcher 'do-not-reopen';
  my @need_info = dispatcher needs =&gt; 'INFO';
  if(dispatcher needs =&gt; 'INFO') ...      # anyone needs INFO
  # Getopt::Long integration: see Log::Report::Dispatcher::mode()
  dispatcher PERL =&gt; 'default', mode =&gt; 'DEBUG', accept =&gt; 'ALL'
     if $debug;
    </pre> </dd> 
<dt><b>report</b>( [\%options], $reason, $message|&lt;$text,%params&gt;, )</dt> 
<dd>The &quot;report&quot; function is sending (for some $reason) a $message to be displayed or logged (by a `dispatcher'). This function is the core for <b>error()</b>, <b>info()</b> etc functions, which are nicer names for this exception throwing: better use those short names. <p>The optional %options are listed below. Quite differently from other functions and methods, they have to be passed in a HASH as first parameter.</p> <p>The $reason is a string like 'ERROR' (for function error()). The $message is a Log::Report::Message object (which is created with the special translation syntax like _<b>_x()</b>).</p> <p>The message may also be a plain piece of $text, or a Log::Report::Exception object. The %params can be used to influence the dispatchers, like real message objects can.</p> <p>This function returns the LIST of dispatchers which accepted the $message. When empty, no back-end has accepted it so the $message was &quot;lost&quot;. Even when no back-end needs the message, the program will still exit when there is a $reason to die().</p>  <pre> -Option  --Default
  errno     $! or 1
  is_fatal  &lt;depends on reason&gt;
  locale    undef
  location  undef
  stack     undef
  to        undef
    </pre> </dd>
</dl> <dl> 
<dt>errno =&gt; INTEGER</dt> 
<dd>When the $reason includes the error text (See &quot;Run modes&quot;), you can overrule the error code kept in $!. In other cases, the return code defaults to 1 (historical UNIX behavior). When the message $reason (combined with the run-mode) is severe enough to stop the program, this value as return code of the program. The use of this option itself will not trigger an die().</dd> 
<dt>is_fatal =&gt; BOOLEAN</dt> 
<dd>Some logged exceptions are fatal, other aren't. The default usually is correct. However, you may want an error to be caught (usually with <b>try()</b>), redispatch it to syslog, but without it killing the main program.</dd> 
<dt>locale =&gt; $locale</dt> 
<dd>Use this specific $locale, in stead of the user's preference.</dd> 
<dt>location =&gt; $location</dt> 
<dd>When defined, this location is used in the display. Otherwise, it is determined automatically if needed. An empty string will disable any attempt to display this line.</dd> 
<dt>stack =&gt; \@trace</dt> 
<dd>When defined, that data is used to display the call stack. Otherwise, it is collected via caller() if needed.</dd> 
<dt>to =&gt; $name|\@names</dt> 
<dd>Sent the $message only to the named dispatchers. Ignore unknown @names. Still, the dispatcher needs to be enabled and accept the $reason.</dd>
</dl> <p>» example: for use of <b>report()</b></p>

<pre>  # long syntax example
  report TRACE =&gt; &quot;start processing now&quot;;
  report INFO  =&gt; '500: ' . __'Internal Server Error';
  # explicit dispatcher, no translation
  report {to =&gt; 'syslog'}, NOTICE =&gt; &quot;started process $$&quot;;
  notice &quot;started process $$&quot;, _to =&gt; 'syslog';   # same
  # short syntax examples
  trace &quot;start processing now&quot;;
  warning  __x'Disk {percent%.2f}% full', percent =&gt; $p
      if $p &gt; 97;
  # error message, overruled to be printed in Brazilian
  report {locale =&gt; 'pt_BR'},
        WARNING =&gt; &quot;do this at home!&quot;;
</pre> <dl> 
<dt><b>try</b>(CODE, %options)</dt> 
<dd>Execute the &quot;CODE&quot; while blocking all dispatchers as long as it is running. The exceptions which occur while running the &quot;CODE&quot; are caught until it has finished. When there where no fatal errors, the result of the &quot;CODE&quot; execution is returned. <p>After the &quot;CODE&quot; was tried, the $@ will contain a Log::Report::Dispatcher::Try object, which contains the collected messages. Read that manual page to understand &quot;try&quot;.</p> <p>Run-time errors from Perl and die's, croak's and confess's within the program (which shouldn't appear, but you never know) are collected into an Log::Report::Message object, using Log::Report::Die.</p> <p>The %options are passed to the constructor of the try-dispatcher, see <b>Log::Report::Dispatcher::Try::new()</b>. For instance, you may like to add &quot;mode =&gt; 'DEBUG'&quot;, or &quot;accept =&gt; 'ERROR-'&quot;.</p> <p><b>Be warned</b> that the parameter to &quot;try&quot; is a &quot;CODE&quot; reference. This means that you shall not use a comma after the block when there are %options specified. On the other hand, you shall use a semi-colon after the block if there are no arguments.</p> <p><b>Be warned</b> that the &quot;{}&quot; are interpreted as subroutine, which means that --for instance-- it has its own @_ parameter list. The manual-page of Try::Tiny lists a few more side-effects of this.</p> <p>» example:</p>  <pre>  my $x = try { 3/$x };  # mind the ';' !!
  if($@) {               # signals something went wrong
  if(try {...}) {        # block ended normally, returns bool
  try { ... }            # no comma!!
     mode =&gt; 'DEBUG', accept =&gt; 'ERROR-';
  try sub { ... },       # with comma, also \&amp;function
     mode =&gt; 'DEBUG', accept =&gt; 'ALL';
  my $response = try { $ua-&gt;request($request) };
  if(my $e = $@-&gt;wasFatal) ...
    </pre> </dd>
</dl> <h3>Abbreviations for <b>report()</b></h3>
<p>The following functions are all wrappers for calls to <b>report()</b>, and available when &quot;syntax is SHORT&quot; (by default, see <b>import()</b>). You cannot specify additional options to influence the behavior of report(), which are usually not needed anyway.</p>
<dl> 
<dt><b>alert</b>($message)</dt> 
<dd>Short for &quot;report ALERT =&gt; $message&quot;</dd> 
<dt><b>assert</b>($message)</dt> 
<dd>Short for &quot;report ASSERT =&gt; $message&quot;</dd> 
<dt><b>error</b>($message)</dt> 
<dd>Short for &quot;report ERROR =&gt; $message&quot;</dd> 
<dt><b>failure</b>($message)</dt> 
<dd>Short for &quot;report FAILURE =&gt; $message&quot;</dd> 
<dt><b>fault</b>($message)</dt> 
<dd>Short for &quot;report FAULT =&gt; $message&quot;</dd> 
<dt><b>info</b>($message)</dt> 
<dd>Short for &quot;report INFO =&gt; $message&quot;</dd> 
<dt><b>mistake</b>($message)</dt> 
<dd>Short for &quot;report MISTAKE =&gt; $message&quot;</dd> 
<dt><b>notice</b>($message)</dt> 
<dd>Short for &quot;report NOTICE =&gt; $message&quot;</dd> 
<dt><b>panic</b>($message)</dt> 
<dd>Short for &quot;report PANIC =&gt; $message&quot;</dd> 
<dt><b>trace</b>($message)</dt> 
<dd>Short for &quot;report TRACE =&gt; $message&quot;</dd> 
<dt><b>warning</b>($message)</dt> 
<dd>Short for &quot;report WARNING =&gt; $message&quot;</dd>
</dl> <h3>Messages (optionally translatable)</h3>
<p>Even when you do not support translations (yet) you may want to use message objects to improve the logging feature. For instance, you get very powerful interpolation from String::Print.</p>
<p>The language translations are initiate by limited set of functions which contain <b>two under-scores</b> (&quot;__&quot;) in their name. Most of them return a Log::Report::Message object.</p>
<p><b>Be warned(1)</b> that -in general- its considered very bad practice to combine multiple translations into one message: translating may also affect the order of the translated components. Besides, when the person which translates only sees smaller parts of the text, his (or her) job becomes more complex. So:</p>

<pre>  print __&quot;Hello&quot; . ', ' . __&quot;World!&quot;;  # works, but to be avoided
  print __&quot;Hello, World!&quot;;              # preferred, complete sentence
</pre>
<p>The the former case, tricks with overloading used by the Log::Report::Message objects will still make delayed translations work.</p>
<p>In normal situations, it is not a problem to translate interpolated values:</p>

<pre>  print __&quot;the color is {c}&quot;, c =&gt; __&quot;red&quot;;
</pre>
<p><b>Be warned(2)</b> that using &quot;__'Hello'&quot; will produce a syntax error like &quot;String found where operator expected at .... Can't find string terminator &quot;'&quot; anywhere before EOF&quot;. The first quote is the cause of the complaint, but the second generates the error. In the early days of Perl, the single quote was used to separate package name from function name, a role which was later replaced by a double-colon. So &quot;__'Hello'&quot; gets interpreted as &quot;__::Hello '&quot;. Then, there is a trailing single quote which has no counterpart.</p>
<dl> 
<dt><b>N__</b>($msgid)</dt> 
<dd>Label to indicate that the string is a text which will be translated later. The function itself does nothing. See also N_<b>_w()</b>. <p>This no-op function is used as label to the xgettext program to build the translation tables.</p> <p>» example: how to use &quot;N__()&quot;</p>  <pre>  # add three msgids to the translation table
  my @colors = (N__&quot;red&quot;, N__&quot;green&quot;, N__&quot;blue&quot;);
  my @colors = N__w &quot;red green blue&quot;;   # same
  print __ $colors[1];                  # translate green
  # using __(), would work as well
  my @colors = (__&quot;red&quot;, __&quot;green&quot;, __&quot;blue&quot;);
  print $colors[1];
  # however: this will always create all Log::Report::Message objects,
  # where maybe only one is used.
    </pre> </dd> 
<dt><b>N__n</b>($single_msgid, $plural_msgid)</dt> 
<dd>Label to indicate that the two MSGIDs are related, the first as single, the seconds as its plural. Only used to find the text fragments to be translated. The function itself does nothing. <p>» example: how to use N_<b>_n()</b></p>  <pre>  my @save = N__n &quot;save file&quot;, &quot;save files&quot;;
  my @save = (N__n &quot;save file&quot;, &quot;save files&quot;);
  my @save = N__n(&quot;save file&quot;, &quot;save files&quot;);
  # be warned about SCALARs in prototype!
  print __n @save, $nr_files;  # wrong!
  print __n $save[0], $save[1], @files, %vars;
    </pre> </dd> 
<dt><b>N__w</b>($string)</dt> 
<dd>This extension to the Locale::TextDomain syntax, is a combined &quot;qw&quot; (list of quoted words) and N__() into a list of translatable words. <p>» example: of N_<b>_w()</b></p>  <pre>  my @colors = (N__&quot;red&quot;, N__&quot;green&quot;, N__&quot;blue&quot;);
  my @colors = N__w&quot;red green blue&quot;;  # same
  print __ $colors[1];
    </pre> </dd> 
<dt><b>__</b>($msgid)</dt> 
<dd>This function (name is <b>two</b> under-score characters) will cause the $msgid to be replaced by the translations when doing the actual output. Returned is a Log::Report::Message object, which will be used in translation later. Translating is invoked when the object gets stringified. When you have no translation tables, the $msgid will be shown untranslated. <p>If you need options for <b>Log::Report::Message::new()</b> then use _<b>_x()</b>; the prototype of this function does not permit parameters: it is a prefix operator!</p> <p>» example: how to use &quot;__()&quot;</p>  <pre>  print __&quot;Hello World&quot;;      # translated into user's language
  print __'Hello World';      # syntax error!
  print __('Hello World');    # ok, translated
  print __&quot;Hello&quot;, &quot; World&quot;;  # World not translated
  my $s = __&quot;Hello World&quot;;    # creates object, not yet translated
  print ref $s;               # Log::Report::Message
  print $s;                   # ok, translated
  print $s-&gt;toString('fr');   # ok, forced into French
    </pre> </dd> 
<dt><b>__n</b>($msgid, $plural_msgid, $count, PAIRS)</dt> 
<dd>It depends on the value of $count (and the selected language) which text will be displayed. When translations can not be performed, then $msgid will be used when $count is 1, and PLURAL_MSGSID in other cases. However, some languages have more complex schemes than English. <p>The &quot;PAIRS&quot; are options for <b>Log::Report::Message::new()</b> and variables to be filled in.</p> <p>» example: how to use &quot;__n()&quot;</p>  <pre>  print __n &quot;one&quot;, &quot;more&quot;, $a;
  print __n(&quot;one&quot;, &quot;more&quot;, $a), &quot;\n&quot;;
  print +(__n &quot;one&quot;, &quot;more&quot;, $a), &quot;\n&quot;;
  # new-lines are ignore at lookup, but printed.
  print __n &quot;one\n&quot;, &quot;more\n&quot;, $a;
  # count is in scalar context
  # the value is also available as _count
  print __n &quot;found one\n&quot;, &quot;found {_count}\n&quot;, @r;
  # ARRAYs and HASHes are counted
  print __n &quot;one&quot;, &quot;more&quot;, \@r;
    </pre> </dd> 
<dt><b>__nx</b>($msgid, $plural_msgid, $count, PAIRS)</dt> 
<dd>It depends on the value of $count (and the selected language) which text will be displayed. See details in _<b>_n()</b>. After translation, the VARIABLES will be filled-in. <p>The &quot;PAIRS&quot; are options for <b>Log::Report::Message::new()</b> and variables to be filled in.</p> <p>» example: how to use &quot;__nx()&quot;</p>  <pre>  print __nx &quot;one file&quot;, &quot;{_count} files&quot;, $nr_files;
  print __nx &quot;one file&quot;, &quot;{_count} files&quot;, @files;
  local $&quot; = ', ';
  print __nx &quot;one file: {f}&quot;, &quot;{_count} files: {f}&quot;, @files, f =&gt; \@files;
    </pre> </dd> 
<dt><b>__x</b>($msgid, PAIRS)</dt> 
<dd>Translate the $msgid and then interpolate the VARIABLES in that string. Of course, translation and interpolation is delayed as long as possible. Both OPTIONS and VARIABLES are key-value pairs. <p>The &quot;PAIRS&quot; are options for <b>Log::Report::Message::new()</b> and variables to be filled in.</p> <p>» example: how to use &quot;__x()&quot;</p> <p>This is by far the most used message constructor.</p>  <pre>  print __x&quot;Name {person.name}&quot;, person =&gt; $person_obj;
  error __x&quot;Too many options: max 5, got {count}&quot;, count =&gt; $c;
  fault __x&quot;Cannot open file {f}&quot;, f =&gt; $input_filename;
    </pre> </dd> 
<dt><b>__xn</b>($single_msgid, $plural_msgid, $count, $paurs)</dt> 
<dd>Same as _<b>_nx()</b>, because we have no preferred order for 'x' and 'n'.</dd>
</dl> <h3>Messages with Context</h3>
<p>In Log::Report, the message context (&quot;mgsctxt&quot; in the PO-files --in the translation tables) can be used in a very powerful way. Read all about it in Log::Report::Translator::Context</p>
<p>The msgctxt versions of the tranditional gettext infrastructure are far less useful for Log::Report, because we can easily work with different text domains within the same program. That should avoid most of the accidental translation conflicts between components of the code.</p>
<p>Just for compatibility with Locale::TextDomain and completeness, the 'p' versions of above methods are supported. See examples for these functions in Locale::TextDomain.</p>
<p><b>Warnings:</b> Functions &quot;N__p()&quot; and &quot;N__np()&quot; seem not to be usable in reality, hence not implemented. The script <i>xgettext-perl</i> and Log::Report::Extract::PerlPPI (both in the Log::Report::Lexicon distribution) do not yet support these functions.</p>
<dl> 
<dt><b>__np</b>($msgctxt, $msgid, $plural, count)</dt> 
 
<dt><b>__npx</b>($msgctxt, $msgid, $plural, count, PAIRS)</dt> 
 
<dt><b>__p</b>($msgctxt, $msgid)</dt> 
 
<dt><b>__px</b>($msgctxt, $msgid, PAIRS)</dt> 

</dl> <h3>Configuration</h3>
<dl> 
<dt><b>default_dispatcher_mode</b>()</dt> 
<dd>[1.46] Returns the default run mode.</dd> 
<dt>$obj-&gt;<b>import</b>( [$level,][$domain,] %options )</dt> 
<dd>The import is automatically called when the package is compiled. For all packages but one in your distribution, it will only contain the name of the $domain. <p>For one package, the import list may additionally contain textdomain configuration %options. These %options are used for all packages which use the same $domain. These are alternatives:</p>  <pre>  # Do not use variables in the %*config!  They are not yet initialized
  # when Log::Report-&gt;import is run!!!
  use Log::Report 'my-domain', %config, %domain_config;
  use Log::Report 'my-domain', %config;
  textdomain 'my-domain', %domain_config;   # vars allowed
    </pre> <p>The latter syntax has major advantages, when the configuration of the domain is determined at run-time. It is probably also easier to understand.</p> <p>See <b>Log::Report::Domain::configure()</b>, for the <b>list of </b><b>%options</b> for the domain configuration. Here, we only list the options which are related to the normal import behavior.</p> <p>The export $level is a plus (+) followed by a number, for instance +1, to indicate to on which caller level we need to work. This is used in Log::Report::Optional. It defaults to '0': my direct caller.</p>  <pre> -Option       --Default
  import         undef
  message_class  Log::Report::Message
  mode           'NORMAL'
  syntax         'SHORT'
    </pre> </dd>
</dl> <dl> 
<dt>import =&gt; $function|\@functions</dt> 
<dd>[0.998] When not specified, the &quot;syntax&quot; option determines the list of @functions which are being exported. With this option, the &quot;syntax&quot; option is ignored and only the specified @functions are imported.</dd> 
<dt>message_class =&gt; CLASS</dt> 
<dd>[1.08] Use a more powerful message object class, for instance because your messages need extra attributes. The provided CLASS must extend Log::Report::Message</dd> 
<dt>mode =&gt; LEVEL</dt> 
<dd>This sets the default mode for all created dispatchers. You can also selectively change the output mode, like <br/> dispatcher PERL =&gt; 'default', mode =&gt; 3</dd> 
<dt>syntax =&gt; 'REPORT'|'SHORT'|'LONG'</dt> 
<dd>The SHORT syntax will add the report abbreviations (like function <b>error()</b>) to your name-space. Otherwise, each message must be produced with <b>report()</b>. &quot;LONG&quot; is an alternative to &quot;REPORT&quot;: both do not pollute your namespace with the useful abbrev functions.</dd>
</dl> <p>» example: of import</p>

<pre>  use Log::Report mode =&gt; 3;      # '3' or 'DEBUG', no domain given
  use Log::Report 'my-domain';    # in each package producing messages
  use Log::Report 'my-domain',    # in one package, top of distr
    mode            =&gt; 'VERBOSE',
    syntax          =&gt; 'REPORT',  # report ERROR, not error()
    translator      =&gt; Log::Report::Translator::POT-&gt;new(
       lexicon =&gt; '/home/mine/locale', # translation tables
    ),
    native_language =&gt; 'nl_NL';   # untranslated msgs are Dutch
  use Log::Report import =&gt; 'try';     # or ARRAY of functions
</pre> <dl> 
<dt><b>textdomain</b>( &lt;[$name],$config&gt;|&lt;$name, 'DELETE'|'EXISTS'&gt;|$domain )</dt> 
<dd>[1.00] Without CONFIGuration, this returns the Log::Report::Domain object which administers the $domain, by default the domain effective in the scope of the package. <p>A very special case is &quot;&quot;DELETE&quot;&quot;, which will remove the domain configuration. [1.20] &quot;&quot;EXISTS&quot;&quot; will check for existence: when it exists, it will be returned, but a domain will not be automagically created.</p> <p>[1.20] You may also pass a pre-configured domain.</p> </dd>
</dl> <h3>Reasons</h3>
<dl> 
<dt>$class-&gt;<b>needs</b>( $reason, [$reasons] )</dt> 
<dd>Returns &quot;true&quot; when the reporter needs any of the $reasons, when any of the active dispatchers is collecting messages in the specified level. This is useful when the processing of data for the message is relatively expensive, but for instance only required in debug mode. <p>» example:</p>  <pre>  if(Log::Report-&gt;needs('TRACE'))
  {  my @args = ...expensive calculation...;
     trace &quot;your options are: @args&quot;;
  }
    </pre> </dd>
</dl> <h2>DETAILS</h2> <h3>Introduction</h3>
<p>Getting messages to users and logs. The distincting concept of this module, is that three tasks which are strongly related are merged into one simple syntax. The three tasks:</p>
<ul> <li>produce some text on a certain condition,</li> <li>translate it to the proper language, and</li> <li>deliver it in some way to a user.</li>
</ul>
<p>Text messages in Perl are produced by commands like &quot;print&quot;, &quot;die&quot;, &quot;warn&quot;, &quot;carp&quot;, or &quot;croak&quot;. But where is that output directed to? Translations is hard. There is no clean exception mechanism.</p>
<p>Besides, the &quot;print&quot;/&quot;warn&quot;/&quot;die&quot; together produce only three different output &quot;levels&quot; with a message. Think of the variation syslog offers: more than 7 levels. Many people manually implement their own tricks to get additional levels, like verbose and debug flags. Log::Report offers that variety.</p>
<p>The (optional) translations use the beautiful syntax defined by Locale::TextDomain, with some own extensions (of course). A very important difference is that translations are delayed till the delivery step: until a dispatcher actually writes your message into a file, sends it to syslog, or shows it on the screen. This means that the pop-up in the graphical interface of the user may show the text in the language of the user --say Chinese in utf8--, but at the same time syslog may write the latin1 English version of the same message.</p>
<p><i>Lightweight Log::Report::Optional</i></p>
<p>When you want to use Log::Report features as cheap as possible, you may use Log::Report::Optional in your module. In this case, your module can use error() and &quot;__x()&quot; with very little cost: they will not build internal objects and support translations. It's fast and few dependencies.</p>
<p>The beauty is, then when the main program which uses module does initiate the full Log::Report functionality, then your module will also switch to full support mode.</p>
<p><i>Background ideas</i></p>
<p>The following ideas are the base of this implementation:</p>
<ul> <li>simplification <p>Handling errors and warnings is probably the most labor-intensive task for a programmer: when programs are written correctly, up-to three-quarters of the code is related to testing, reporting, and handling (problem) conditions. Simplifying the way to create reports, simplifies programming and maintenance.</p> </li> <li>multiple dispatchers <p>It is not the location where the (for instance) error occurs which determines what will happen with the text, but the main application which uses the the complaining module has control. Messages have a reason. Based on the `reason' classification, they can get ignored, send to one or multiple dispatchers, like Log::Dispatch, Log::Log4perl, or UNIX syslog.</p> </li> <li>delayed translations <p>The background ideas are that of Locale::TextDomain, based on gettext(). However, in the &quot;Log::Report&quot; infrastructure, translations are postponed until the text is dispatched to a screen or log-file; the same report can be sent to syslog in (for instance) English and to the user interface in Dutch.</p> </li> <li>context sensitive <p>Using contexts, you can set-up how to translate or rewrite messages, to improve messages. A typical problem is whether to use gender in text (use 'his' or 'her'): you can set a gender in a context, and the use translation tables to pick the right one.</p> </li>
</ul> <h3>Error handling models</h3>
<p>There are two approaches to handling errors and warnings. In the first approach, as produced by &quot;die&quot;, &quot;warn&quot; and the &quot;carp&quot; family of commands, the program handles the problem immediately on the location where the problem appears. In the second approach, an <i>exception</i> is thrown on the spot where the problem is created, and then somewhere else in the program the condition is handled.</p>
<p>The implementation of exceptions in Perl5 is done with a eval-die pair: on the spot where the problem occurs, &quot;die&quot; is called. But, because of the execution of that routine is placed within an &quot;eval&quot;, the program as a whole will not die, just the execution of a part of the program will seize. However, what if the condition which caused the routine to die is solvable on a higher level? Or what if the user of the code doesn't bother that a part fails, because it has implemented alternatives for that situation? Exception handling is quite clumsy in Perl5.</p>
<p>The &quot;Log::Report&quot; set of distributions let modules concentrate on the program flow, and let the main program decide on the report handling model. The infrastructure to translate messages into multiple languages, whether to create exceptions or carp/die, to collect longer explanations with the messages, to log to mail or syslog, and so on, is decided in pluggable back-ends.</p>
<p><i>The Reason for the report</i></p>
<p>Traditionally, perl has a very simple view on error reports: you either have a warning or an error. However, it would be much clearer for user's and module-using applications, when a distinction is made between various causes. For instance, a configuration error is quite different from a disk-full situation. In &quot;Log::Report&quot;, the produced reports in the code tell <i>what</i> is wrong. The main application defines loggers, which interpret the cause into (syslog) levels.</p>
<p>Defined by &quot;Log::Report&quot; are</p>
<ul> <li>trace (debug, program) <p>The message will be used when some logger has debugging enabled. The messages show steps taken by the program, which are of interest by the developers and maintainers of the code, but not for end-users.</p> </li> <li>assert (program) <p>Shows an unexpected condition, but continues to run. When you want the program to abort in such situation, that use &quot;panic&quot;.</p> </li> <li>info (verbose, program) <p>These messages show larger steps in the execution of the program. Experienced users of the program usually do not want to see all these intermediate steps. Most programs will display info messages (and higher) when some &quot;verbose&quot; flag is given on the command-line.</p> </li> <li>notice (program) <p>An user may need to be aware of the program's accidental smart behavior, for instance, that it initializes a lasting &quot;Desktop&quot; directory in your home directory. Notices should be sparse.</p> </li> <li>warning (program) <p>The program encountered some problems, but was able to work around it by smart behavior. For instance, the program does not understand a line from a log-file, but simply skips the line.</p> </li> <li>mistake (user) <p>When a user does something wrong, but what is correctable by smart behavior of the program. For instance, in some configuration file, you can fill-in &quot;yes&quot; or &quot;no&quot;, but the user wrote &quot;yeah&quot;. The program interprets this as &quot;yes&quot;, producing a mistake message as warning.</p> <p>It is much nicer to tell someone that he/she made a mistake, than to call that an error.</p> </li> <li>error (user) <p>The user did something wrong, which is not automatically correctable or the program is not willing to correct it automatically for reasons of code quality. For instance, an unknown option flag is given on the command-line. These are configuration issues, and have no useful value in $!. The program will be stopped, usually before taken off.</p> </li> <li>fault (system) <p>The program encountered a situation where it has no work-around. For instance, a file cannot be opened to be written. The cause of that problem can be some user error (i.e. wrong filename), or external (you accidentally removed a directory yesterday). In any case, the $! ($ERRNO) variable is set here.</p> </li> <li>alert (system) <p>Some external cause disturbs the execution of the program, but the program stays alive and will try to continue operation. For instance, the connection to the database is lost. After a few attempts, the database can be reached and the program continues as if nothing happened. The cause is external, so $! is set. Usually, a system administrator needs to be informed about the problem.</p> </li> <li>failure (system) <p>Some external cause makes it impossible for this program to continue. $! is set, and usually the system administrator wants to be informed. The program will die.</p> <p>The difference with &quot;fault&quot; is subtile and not always clear. A fault reports an error returned by an operating system call, where the failure would report an operational problem, like a failing mount.</p> </li> <li>panic (program) <p>All above report classes are expected: some predictable situation is encountered, and therefore a message is produced. However, programs often do some internal checking. Of course, these conditions should never be triggered, but if they do... then we can only stop.</p> <p>For instance, in an OO perl module, the base class requires all sub-classes to implement a certain method. The base class will produce a stub method with triggers a panic when called. The non-dieing version of this test &quot;assert&quot;.</p> </li>
</ul>
<p><i>Debugging</i> or being &quot;verbose&quot; are run-time behaviors, and have nothing directly to do with the type of message which is produced. These two are <b>modes</b> which can be set on the dispatchers: one dispatcher may be more verbose that some other.</p>
<p>On purpose, we do not use the terms &quot;die&quot; or &quot;fatal&quot;, because the dispatcher can be configured what to do in cause of which condition. For instance, it may decide to stop execution on warnings as well.</p>
<p>The terms &quot;carp&quot; and &quot;croak&quot; are avoided, because the program cause versus user cause distinction (warn vs carp) is reflected in the use of different reasons. There is no need for &quot;confess&quot; and &quot;croak&quot; either, because the dispatcher can be configured to produce stack-trace information (for a limited sub-set of dispatchers)</p>
<p>Report level comparison</p>
<p>Various frameworks used with perl programs define different labels to indicate the reason for the message to be produced.</p>

<pre>  Perl5 Log::Dispatch Syslog Log4Perl Log::Report
  print   0,debug     debug  debug    trace
  print   0,debug     debug  debug    assert
  print   1,info      info   info     info
  warn\n  2,notice    notice info     notice
  warn    3,warning   warn   warn     mistake
  carp    3,warning   warn   warn     warning
  die\n   4,error     err    error    error
  die     5,critical  crit   fatal    fault
  croak   6,alert     alert  fatal    alert
  croak   7,emergency emerg  fatal    failure
  confess 7,emergency emerg  fatal    panic
</pre>
<p><i>Run modes</i></p>
<p>The run-mode change which messages are passed to a dispatcher, the verbosity. It takes a different angle than the dispatch filters: the mode changes behavioral aspects of the messages, which are described in detail in &quot;Processing the message&quot; in Log::Report::Dispatcher. However, it should behave as you expect: the DEBUG mode shows more than the VERBOSE mode, and both show more than the NORMAL mode.</p>
<p>» Example: extract run mode from Getopt::Long</p>
<p>The GetOptions() function will count the number of &quot;v&quot; options on the command-line when a &quot;+&quot; is after the option name.</p>

<pre>  use Log::Report;
  use Getopt::Long qw(:config no_ignore_case bundling);
  my $mode;    # defaults to NORMAL
  GetOptions 'v+'        =&gt; \$mode,
             'verbose=i' =&gt; \$mode,
             'mode=s'    =&gt; \$mode
      or exit 1;
  dispatcher 'PERL', 'default', mode =&gt; $mode;
</pre>
<p>Now, &quot;-vv&quot; will set $mode to 2, as will &quot;--verbose 2&quot; and &quot;--verbose=2&quot; and &quot;--mode=ASSERT&quot;. Of course, you do not need to provide all these options to the user: make a choice.</p>
<p>» Example: the mode of a dispatcher</p>

<pre>  my $mode = dispatcher(find =&gt; 'myname')-&gt;mode;
</pre>
<p>» Example: run-time change mode of a dispatcher</p>
<p>To change the running mode of the dispatcher, you can do</p>

<pre>  dispatcher mode =&gt; DEBUG =&gt; 'myname';
</pre>
<p>However, be warned that this does not change the types of messages accepted by the dispatcher! So: probably you will not receive the trace, assert, and info messages after all. So, probably you need to replace the dispatcher with a new one with the same name:</p>

<pre>  dispatcher FILE =&gt; 'myname', to =&gt; ..., mode =&gt; 'DEBUG';
</pre>
<p>This may reopen connections (depends on the actual dispatcher), which might be not what you wish to happened. In that case, you must take the following approach:</p>

<pre>  # at the start of your program, overrule the default 'NOTICE-' !!
  dispatcher FILE =&gt; 'myname', to =&gt; ..., accept =&gt; 'ALL';
  # now it works
  dispatcher mode =&gt; DEBUG =&gt; 'myname';    # debugging on
  ...
  dispatcher mode =&gt; NORMAL =&gt; 'myname';   # debugging off
</pre>
<p>Of course, this comes with a small overall performance penalty.</p>
<p><i>Exceptions</i></p>
<p>The simple view on live says: you 're dead when you die. However, more complex situations try to revive the dead. Typically, the &quot;die&quot; is considered a terminating exception, but not terminating the whole program, but only some logical block. Of course, a wrapper round that block must decide what to do with these emerging problems.</p>
<p>Java-like languages do not &quot;die&quot; but throw exceptions which contain the information about what went wrong. Perl modules like &quot;Exception::Class&quot; simulate this. It's a hassle to create exception class objects for each emerging problem, and the same amount of work to walk through all the options.</p>
<p>Log::Report follows a simpler scheme. Fatal messages will &quot;die&quot;, which is caught with &quot;eval&quot;, just the Perl way (used invisible to you). However, the wrapper gets its hands on the message as the user has specified it: untranslated, with all unprocessed parameters still at hand.</p>

<pre>  try { fault __x &quot;cannot open file {file}&quot;, file =&gt; $fn };
  if($@)                         # is Log::Report::Dispatcher::Try
  {   my $cause = $@-&gt;wasFatal;  # is Log::Report::Exception
      $cause-&gt;throw if $cause-&gt;message-&gt;msgid =~ m/ open /;
      # all other problems ignored
  }
</pre>
<p>See Log::Report::Dispatcher::Try and Log::Report::Exception.</p> <h3>Interpolation via formats</h3>
<p>Interpolation via formats is optional.</p>
<p>In shown examples, you see &quot;__x()&quot; everywhere. Using that function is required when you wish to use translations (later in your project), but also has many other benefits. The functions &quot;__x&quot; and friends create a Log::Report::Message object.</p>
<p>Continue reading:</p>
<ul> <li>&quot;Why use format strings?&quot; in Log::Report::Message</li> <li>&quot;Messages with plural forms&quot; in Log::Report::Message</li> <li>&quot;Interpolation with String::Print&quot; in Log::Report::Message</li> <li>&quot;Automatic parameters&quot; in Log::Report::Message</li>
</ul>
<p><i>Translation</i></p>
<p>Translating is optional.</p>
<p>Distribution Log::Report::Lexicon handles translations. It will help you manage all _<b>_x()</b> (and friends) format strings in GNU's PO file format (<i>https://www.gnu.org/software/gettext/manual/html_node/PO-Files.html</i>)</p>
<p>With Log::Report::Template, you can use Log::Report with translations in various website template systems.</p>
<p>Then, Dancer2::Plugin::LogReport brings Log::Report with exceptions and translations to the Dancer2 web framework.</p> <h3>Compared to other solutions in Perl</h3>
<p>Some notes on differences between the Log::Report approach and other Perl concepts.</p>
<p><i>die/warn/Carp</i></p>
<p>Perl's built-in exception system is very primitive: &quot;die&quot; and &quot;warn&quot;. Most programming languages provide a much more detailed exception mechanism.</p>
<p>A typical perl program can look like this:</p>

<pre>  my $dir = '/etc';
  File::Spec-&gt;file_name is_absolute($dir)
      or die &quot;ERROR: directory name must be absolute.\n&quot;;
  -d $dir
      or die &quot;ERROR: what platform are you on?&quot;;
  until(opendir DIR, $dir)
  {   warn &quot;ERROR: cannot read system directory $dir: $!&quot;;
      sleep 60;
  }
  print &quot;Processing directory $dir\n&quot;
      if $verbose;
  while(defined(my $file = readdir DIR))
  {   if($file =~ m/\.bak$/)
      {   warn &quot;WARNING: found backup file $dir/$f\n&quot;;
          next;
      }
      die &quot;ERROR: file $dir/$file is binary&quot;
          if $debug &amp;&amp; -B &quot;$dir/$file&quot;;
      print &quot;DEBUG: processing file $dir/$file\n&quot;
          if $debug;
      open my $fh, &quot;&lt;:encoding(UTF-8)&quot;, &quot;$dir/$file&quot;
          or die &quot;ERROR: cannot read from $dir/$f: $!&quot;;
      $fh-&gt;close
          or croak &quot;ERROR: read errors in $dir/$file: $!&quot;;
  }
</pre>
<p>Where &quot;die&quot;, &quot;warn&quot;, and &quot;print&quot; are used for various tasks. With &quot;Log::Report&quot;, you would write</p>

<pre>  use Log::Report;
  # can be left-out when there is no debug/verbose
  dispatcher PERL =&gt; 'default', mode =&gt; 'DEBUG';
  my $dir = '/etc';
  File::Spec-&gt;file_name is_absolute($dir)
      or mistake &quot;directory name must be absolute&quot;;
  -d $dir
      or panic &quot;what platform are you on?&quot;;
  until(opendir DIR, $dir)
  {   alert &quot;cannot read system directory $dir&quot;;
      sleep 60;
  }
  info &quot;Processing directory $dir&quot;;
  while(defined(my $file = readdir DIR))
  {   if($file =~ m/\.bak$/)
      {   notice &quot;found backup file $dir/$f&quot;;
          next;
      }
      assert &quot;file $dir/$file is binary&quot;
          if -B &quot;$dir/$file&quot;;
      trace &quot;processing file $dir/$file&quot;;
      unless(open my $fh, &quot;&lt;:encoding(UTF-8)&quot;, &quot;$dir/$file&quot;)
      {   error &quot;no permission to read from $dir/$f&quot; if $!==ENOPERM;
          fault &quot;unable to read from $dir/$f&quot;;  # or better
      }
      $fh-&gt;close
          or failure &quot;read errors in $dir/$file&quot;;
  }
</pre>
<p>A lot of things are quite visibly different, and there are a few smaller changes. There is no need for a new-line after the text of the message. When applicable (error about system problem), then the $! is added automatically.</p>
<p><i>Log::Dispatch and Log::Log4perl</i></p>
<p>The two major logging frameworks for Perl are Log::Dispatch and Log::Log4perl; both provide a pluggable logging interface.</p>
<p>Both frameworks do not have (gettext or maketext) language translation support, which has various consequences. When you wish for to report in some other language, it must be translated before the logging function is called. This may mean that an error message is produced in Chinese, and therefore also ends-up in the syslog file in Chinese. When this is not your language, you have a problem.</p>
<p>Log::Report translates only in the back-end, which means that the user may get the message in Chinese, but you get your report in your beloved Dutch. When no dispatcher needs to report the message, then no time is lost in translating.</p>
<p>With both logging frameworks, you use terminology comparable to syslog: the module programmer determines the seriousness of the error message, not the application which integrates multiple modules. This is the way perl programs usually work, but often the cause for inconsequent user interaction.</p>
<p><i>Locale::gettext and Locate::TextDomain</i></p>
<p>Both on GNU gettext based implementations can be used as translation frameworks. Locale::TextDomain syntax is supported, with quite some extensions. Read the excellent documentation of Locale::TextDomain. Only the tried access via &quot;$__&quot; and &quot;%__&quot; are not supported.</p>
<p>The main difference with these modules is the moment when the translation takes place. In Locale::TextDomain, an &quot;__x()&quot; will result in an immediate translation request via gettext(). &quot;Log::Report&quot;'s version of &quot;__x()&quot; will only capture what needs to be translated in an object. When the object is used in a print statement, only then the translation will take place. This is needed to offer ways to send different translations of the message to different destinations.</p>
<p>To be able to postpone translation, objects are returned which stringify into the translated text.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: a message object is reported with more parameters.</dt> 
<dd>Cast by report()</dd> 
<dt>Error: even length parameter list for __x at $where</dt> 
<dd>Cast by &quot;__x()&quot;</dd> 
<dt>Error: message_class $class does not extend $base</dt> 
<dd>Cast by import()</dd> 
<dt>Error: no domain for configuration options in $fn line $line</dt> 
<dd>Cast by import()</dd> 
<dt>Error: odd length parameter list with '$msg'.</dt> 
<dd>Cast by report()</dd> 
<dt>Error: odd length parameter list with object '$msg'.</dt> 
<dd>Cast by report()</dd> 
<dt>Error: only one dispatcher name accepted in SCALAR context.</dt> 
<dd>In SCALAR context, only one dispatcher name accepted The <b>dispatcher()</b> method returns the Log::Report::Dispatcher objects which it has accessed. When multiple names where given, it wishes to return a LIST of objects, not the count of them. Cast by dispatcher()</dd> 
<dt>Error: syntax flag must be either SHORT or REPORT, not `$flag' in $fn line $line</dt> 
<dd>Cast by import()</dd> 
<dt>Error: textdomain `$domain' for translator not defined</dt> 
<dd>Cast by import()</dd> 
<dt>Error: the 'filter' sub-command needs a CODE reference.</dt> 
<dd>Cast by dispatcher()</dd> 
<dt>Error: the 'needs' sub-command parameter '$need' is not a reason.</dt> 
<dd>Cast by dispatcher()</dd> 
<dt>Error: token '$token' not recognized as reason.</dt> 
<dd>Cast by report()</dd> 
<dt>Error: translator must be a $pkg object for $domain</dt> 
<dd>Cast by import()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
