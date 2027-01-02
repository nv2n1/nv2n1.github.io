---
title: "Log::Report::Message(3)"
name: "log-report-message"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-message/"
description: "Log::Report::Message – a piece of text to be translated"
---

<p>Log::Report::Message – a piece of text to be translated</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Message is extended by
   Dancer2::Plugin::LogReport::Message
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Objects created by Log::Report's __ functions
  # Full feature description in the DETAILS section
  # no interpolation
  __"Hello, World";
  # with interpolation
  __x"age {years}", years =&gt; 12;
  # interpolation for one or many
  my $nr_files = @files;
  __nx"one file", "{_count} files", $nr_files;
  __nx"one file", "{_count} files", \@files;
  # interpolation of arrays
  __x"price-list: {prices%.2f}", prices =&gt; \@prices, _join =&gt; ', ';
  # white-spacing on msgid preserved
  print __"\tCongratulations,\n";
  print "\t", __("Congratulations,"), "\n";  # same
  # Object serialization support
  my $clone = Log::Report::Message-&gt;thaw($msg-&gt;freeze);</code></pre><h2>DESCRIPTION</h2>
<p>Any use of a constructor function exported by Log::Report, like &quot;__()&quot; (the function is named underscore-underscore) or &quot;__x()&quot; (underscore-underscore-x) will result in this Message object. It will capture some environmental information as well.</p>
<p>The optional translation is delayed until it is really needed. Creating an object first and translating it later, might be slower than translating it immediately. However (by design decissions of Log::Report) on the location where the message is produced, we do not yet know in what language to translate it to: that depends on the actual log dispatcher configurations in the main program.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>When the object is used in string context, it will get translated. Implemented as <b>toString()</b>.</dd> 
<dt>overload: <b>'&amp;{}'</b> used as function</dt> 
<dd>When the object is called as function, a new object is created with the data from the original one but updated with the new parameters. Implemented in clone().</dd> 
<dt>overload: <b>'.'</b> concatenation</dt> 
<dd>An (accidental) use of concatenation (a dot where a comma should be used) would immediately stringify the object. This is avoided by overloading that operation.</dd>
</dl> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>clone</b>(%options, $variables)</dt> 
<dd>Returns a new object which copies info from original, and updates it with the specified %options and $variables. The advantage is that the cached translations are shared between the objects. <p>» example: use of <b>clone()</b></p>  <pre>  my $s = __x &quot;found {nr} files&quot;, nr =&gt; 5;
  my $t = $s-&gt;clone(nr =&gt; 3);
  my $t = $s-&gt;(nr =&gt; 3);      # equivalent
  print $s;     # found 5 files
  print $t;     # found 3 files
    </pre> </dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd><b>End-users: do not use this method directly</b>, but use Log::Report::__(), Log::Report::_<b>_x()</b> and friends. The %options is a mixed list of object initiation parameters (all with a leading underscore) and variables to be filled in into the translated &quot;_msgid&quot; string.  <pre> -Option   --Default
  _append    undef
  _category  undef
  _class     undef
  _classes   undef
  _context   undef
  _count     undef
  _domain    &lt;from &quot;use Log::Report&quot;&gt;
  _expand    false
  _join      $&quot; $LIST_SEPARATOR
  _lang      &lt;from locale&gt;
  _msgctxt   undef
  _msgid     undef
  _plural    undef
  _prepend   undef
  _tag       []
  _tags      []
  _to        undef
    </pre> </dd>
</dl> <dl> 
<dt>_append =&gt; $text|$message</dt> 
<dd>Some $text or other $message object which need to be pasted after this message object.</dd> 
<dt>_category =&gt; INTEGER</dt> 
<dd>The category when the real gettext library is used, for instance LC_MESSAGES.</dd> 
<dt>_class =&gt; $tags|\@tags</dt> 
<dd>Deprecated alternative for &quot;_tag&quot;.</dd> 
<dt>_classes =&gt; $tags|\@tags</dt> 
<dd>Deprecated alternative for &quot;_tag&quot;.</dd> 
<dt>_context =&gt; $keyword|\@keywords</dt> 
<dd>[1.00] Set the @keywords which can be used to select alternatives between translations. Read the DETAILS section in Log::Report::Translator::Context</dd> 
<dt>_count =&gt; INTEGER|ARRAY|HASH</dt> 
<dd>When defined, the &quot;_plural&quot; need to be defined as well. When an ARRAY is provided, the length of the ARRAY is taken. When a HASH is given, the number of keys in the HASH is used.</dd> 
<dt>_domain =&gt; $name|$object</dt> 
<dd>The text-domain (translation table) to which this &quot;_msgid&quot; belongs. <p>With this parameter, your can &quot;borrow&quot; translations from other textdomains. Be very careful with this (although there are good use-cases) The xgettext msgid extractor may add the used msgid to this namespace as well. To avoid that, add a harmless '+':</p>  <pre>  print __x(+&quot;errors&quot;, _domain =&gt; 'global');
    </pre> <p>The extractor will not take the msgid when it is an expression. The '+' has no effect on the string at runtime.</p> </dd> 
<dt>_expand =&gt; BOOLEAN</dt> 
<dd>Indicates whether variables are to be filled-in; whether &quot;__x&quot; or &quot;__&quot; was used to define the message.</dd> 
<dt>_join =&gt; $separator</dt> 
<dd>Which $separator string to be used then an ARRAY is being filled-in.</dd> 
<dt>_lang =&gt; ISO</dt> 
<dd>[1.00] Override language setting from locale, for instance because that is not configured correctly (yet). This does not extend to prepended or appended translated message object.</dd> 
<dt>_msgctxt =&gt; $context</dt> 
<dd>[1.22] Message $context in the translation file, the traditional use. Cannot be combined with &quot;_context&quot; on the same msgids.</dd> 
<dt>_msgid =&gt; $msgid</dt> 
<dd>The message label, which refers to some translation information. Usually a string which is close the English version of the message. This will also be used if there is no translation possible/known. <p>Leading white-space &quot;\s&quot; will be added to &quot;_prepend&quot;. Trailing white-space will be added before &quot;_append&quot;.</p> </dd> 
<dt>_plural =&gt; $msgid</dt> 
<dd>Can be used together with &quot;_count&quot;. This plural form of the &quot;_msgid&quot; text is used to simplify the work of translators, and as fallback when no translation is possible: therefore, this can best resemble an English message. <p>White-space at the beginning and end of the string are stripped off. The white-space provided by the &quot;_msgid&quot; will be used.</p> </dd> 
<dt>_prepend =&gt; $text|$message</dt> 
<dd>Some $text or other $message object which need to be glued before this message object.</dd> 
<dt>_tag =&gt; $tags|\@tags</dt> 
<dd>When messages are used for exception based programming, you add a &quot;_tag&quot; parameter to the argument list. Later, with for instance Log::Report::Dispatcher::Try::wasFatal(tag), you can check the category (group, class) of the exception. <p>The $tags is interpreted as comma- and/or blank separated list of class tokens (barewords), the ARRAY lists all tags separately. See <b>tags()</b>.</p> </dd> 
<dt>_tags =&gt; $tags|\@tags</dt> 
<dd>Alternative name for &quot;_tag&quot;</dd> 
<dt>_to =&gt; $dispatcher</dt> 
<dd>Specify the $dispatcher as destination explicitly. Short for &quot;report {to =&gt; NAME}, ...&quot; See <b>to()</b></dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>addTags</b>(@tags)</dt> 
<dd>[1.45] Add zero or more tags to this message.</dd> 
<dt>$obj-&gt;<b>append</b>()</dt> 
<dd>Returns the string or Log::Report::Message object which is appended after this one. Usually &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>classes</b>()</dt> 
<dd>Deprecated alternative for <b>tags()</b>.</dd> 
<dt>$obj-&gt;<b>context</b>()</dt> 
<dd>Returns an HASH if there is a context defined for this message.</dd> 
<dt>$obj-&gt;<b>count</b>()</dt> 
<dd>Returns the count, which is used to select the translation alternatives.</dd> 
<dt>$obj-&gt;<b>domain</b>()</dt> 
<dd>Returns the domain of the first translatable string in the structure.</dd> 
<dt>$obj-&gt;<b>errno</b>( [$errno] )</dt> 
<dd>[1.38] Returns the value of the &quot;_errno&quot; key, to indicate the error number (to be returned from your script). Usually, this method will return &quot;undef&quot;. For FAILURE, FAULT, and ALERT, the errno is by default taken from $! and $?.</dd> 
<dt>$obj-&gt;<b>msgctxt</b>()</dt> 
<dd>The message context for the translation table lookup.</dd> 
<dt>$obj-&gt;<b>msgid</b>()</dt> 
<dd>Returns the msgid which will later be translated.</dd> 
<dt>$obj-&gt;<b>prepend</b>()</dt> 
<dd>Returns the string which is prepended to this one. Usually &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>tags</b>()</dt> 
<dd>[1.44] Returns the LIST of tags which are defined for this message; message group indicators, as often found in exception-based programming.</dd> 
<dt>$obj-&gt;<b>to</b>( [$name] )</dt> 
<dd>Returns the $name of a dispatcher if explicitly specified with the '_to' key. Can also be used to set it. Usually, this will return &quot;undef&quot;, because usually all dispatchers get all messages.</dd> 
<dt>$obj-&gt;<b>valueOf</b>($parameter)</dt> 
<dd>Lookup the named $parameter for the message. All pre-defined names have their own method which should be used with preference. <p>» example:</p> <p>When the message was produced with</p>  <pre>  my @files = qw/one two three/;
  my $msg = __xn
     &quot;found one file: {file}&quot;,
     &quot;found {nrfiles} files: {files}&quot;,
     scalar @files,
     file    =&gt; $files[0],
     files   =&gt; \@files,
     nrfiles =&gt; @files+0,  # or scalar(@files)
     _tags   =&gt; [ 'IO', 'files' ],
     _join   =&gt; ', ';
    </pre> <p>then the values can be takes from the produced message as</p>  <pre>  my $files = $msg-&gt;valueOf('files');  # returns ARRAY reference
  print @$files;                 # 3
  my $count = $msg-&gt;count;       # 3
  my @tags  = $msg-&gt;tags;        # 'IO', 'files'
  if($msg-&gt;taggedWith('files'))  # true
    </pre> <p>Simplified, the above example can also be written as:</p>  <pre>  local $&quot; = ', ';  # Perl default
  my $msg  = __xn
     &quot;found one file: {files}&quot;,
     &quot;found {_count} files: {files}&quot;,
     @files,      # has scalar context
     files   =&gt; \@files,
     _tags   =&gt; 'IO, files';
    </pre> </dd>
</dl> <h3>Processing</h3>
<dl> 
<dt>$obj-&gt;<b>concat</b>( $text|$message, [$prepend] )</dt> 
<dd>This method implements the overloading of concatenation, which is used to delay translations even longer. When $prepend is &quot;true&quot;, the $text or $message (another &quot;Log::Report::Message&quot;) will be prepended, otherwise it is appended in the final display. <p>» example: of concatenation</p>  <pre>  print __&quot;Hello&quot; . ' ' . __&quot;World!\n&quot;;
  print __(&quot;Hello&quot;)-&gt;concat(' ')-&gt;concat(__&quot;World!&quot;)-&gt;concat(&quot;\n&quot;);
    </pre> </dd> 
<dt>$obj-&gt;<b>freeze</b>(%options)</dt> 
<dd>Convert the data of this message into a (nested) HASH which optimally preserves its content. Pass this to <b>thaw()</b> to get the object back. <p>The returned HASH can be serialized safely with (for instance) YAML or JSON. Then, it can be reconstructed from the de-serialized data. At the moment, all facts can be preserved.</p>  <pre> -Option    --Default
  serializer  undef
    </pre> </dd>
</dl> <dl> 
<dt>serializer =&gt; 'JSON'|'Serial'|...</dt> 
<dd>In the future, the specific serializer may influence the frozen output.</dd>
</dl> <p>» example: to thaw a frozen</p>

<pre>  my $clone = Log::Report::Message-&gt;thaw($msg-&gt;freeze);
</pre> <dl> 
<dt>$obj-&gt;<b>inClass</b>($tag|Regexp)</dt> 
<dd>Deprecated alternative for <b>taggedWith()</b>.</dd> 
<dt>$obj-&gt;<b>taggedWith</b>($tag|Regexp)</dt> 
<dd>[1.44] Returns &quot;true&quot; if the message carries the specified $tag (string) or matches the Regexp. The trueth value is the (first matching) tag.</dd> 
<dt>$class-&gt;<b>thaw</b>(\%data, %options)</dt> 
 
<dt>$obj-&gt;<b>toHTML</b>( [$locale] )</dt> 
<dd>[1.11] Translate the message, and then entity encode HTML volatile characters. <p>[1.20] When used in combination with a templating system, you may want to use &quot;&lt;content_for =&quot; 'HTML'&gt;&gt; in Log::Report::Domain::configure(formatter).</p> <p>» example:</p>  <pre>  print $msg-&gt;toHTML('NL');
    </pre> </dd> 
<dt>$obj-&gt;<b>toString</b>( [$locale] )</dt> 
<dd>Translate a message. If not specified, the default locale is used.</dd> 
<dt>$obj-&gt;<b>untranslated</b>()</dt> 
<dd>Return the concatenation of the prepend, msgid, and append strings. Variable expansions within the msgid is not performed.</dd>
</dl> <h2>DETAILS</h2>
<p>The message cast by the Log::Report exception framework can be plain strings. This is sufficient for some cases, for instance: which would you bother much about the content of &quot;trace&quot; messages? Message which are destined for end-users or log-files however, need more care; require a higher quality. In this case, you can better use cast message objects which support interpolation.</p> <h3>Message-IDs</h3>
<p>An exception message as a string is pretty inflexible. It cannot be translated anymore, and it cannot contain related information like an error code. An exception message as an object (as this module implements) is able to contain additional information.</p>
<p>The easiest way to create Log::Report::Message objects, is via the &quot;__x()&quot; (and friends) functions which are exported by Log::Report. These are nearly equivalent:</p>

<pre>  my $msg = Log::Report::Message-&gt;new(_msgid =&gt; &quot;Hello, World!&quot;);
  my $msg = __&quot;Hello, World!&quot;;
</pre>
<p>The name &quot;msgid&quot; is used, because this object can do translations. In the GNU gettext library for translations, the term &quot;msgid&quot; is used to describe the string which has to be looked-up in translation tables. When there are no tables, or the &quot;msgid&quot; is not found, then the output string is equivalent to the &quot;msgid&quot;.</p>
<p>So, without any translation configuration, this happens:</p>

<pre>  my $msg = __&quot;Hello, World!&quot;;
  print &quot;$msg\n&quot;;      # Hello, World!⏎
</pre>
<p>The &quot;__()&quot; function can be used with a static string, although you could do this:</p>

<pre>  my $msg = __&quot;Hello $name!&quot;;      #XXX Don't do this!
  print &quot;$msg\n&quot;;      # Hello Mark!⏎
</pre>
<p>With the &quot;__x()&quot; or &quot;__nx()&quot;, interpolation will take place on the (optionally) translated &quot;msgid&quot; string. This is how to write above:</p>

<pre>  my $msg = __x&quot;Hello {name}!&quot;, name =&gt; $name;
</pre>
<p>So: the &quot;msgid&quot; is usually a <i>format string</i>. Only when you use formats correctly, you will be able to introduce translation later.</p> <h3>Why use format strings?</h3>
<p>Simple perl scripts will use print() with variables in the string. However, when the content of the variable gets more unpredictable or needs some pre-processing, then it gets tricky. When you do want to introduce translations (in the far future of your successful project) it gets impossible. Let me give you some examples:</p>

<pre>  print &quot;product: $name\n&quot;;    # simple perl
  # Will not work because &quot;$name&quot; is interpolated too early
  print translate(&quot;product: $name&quot;), &quot;\n&quot;;
  # This is the gettext solution, with formats
  printf translate(&quot;product: %s\n&quot;), $name;
  # With named in stead of positional parameters
  print translate(&quot;product: {p}\n&quot;, p =&gt; $name);
  # With Log::Report, the translate() is hidden in __x()
  print __x&quot;product: {p}\n&quot;, p =&gt; $name;
</pre>
<p>Besides making translation possible, interpolation via format strings is much cleaner than in the simpelest perl way. For instance, these cases:</p>

<pre>  # Safety measures while interpolation
  my $name = undef;
  print &quot;product: $name\n&quot;;   # uninitialized warning
  print __x&quot;product: {p}\n&quot;, p =&gt; $name;  # --&gt; product: undef
  # Interpolation of more complex data
  my @names = qw/a b c/;
  print &quot;products: &quot;, join(', ', @names), &quot;\n&quot;;
  print __x&quot;products: {p}\n&quot;, p =&gt; \@names;
  # Padded values hard to do without format strings
  print &quot;padded counter: &quot;, ' ' x (6-length $c), &quot;$c\n&quot;;
  printf &quot;padded counter: %6d\n&quot;, $counter;
  print __x&quot;padded counter: {c%6d}\n&quot;, c =&gt; $counter;
</pre>
<p>So: using formats has many advantages. Advice: use simple perl only in &quot;trace&quot; and &quot;assert&quot; messages, maybe also with panics. For serious output of your program, use formatted output.</p> <h3>Messages with plural forms</h3>
<p>The Log::Report::_<b>_xn()</b> message constructor is used when you need a different translation based on the count of one of the inserted fields.</p>

<pre>  fault __x&quot;cannot read {file}&quot;, file =&gt; $fn;
  # --&gt; FAULT: cannot read /etc/shadow: Permission denied\n
  print __xn&quot;directory {dir} contains one file&quot;,
            &quot;directory {dir} contains {nr_files} files&quot;,
            scalar(@files),            # (1) (2) (3)
            nr_files =&gt; scalar @files, # (4)
            dir      =&gt; $dir;
</pre>
<p>(1) this required third parameter is used to switch between the different plural forms. English has only two forms, but some languages have many more.</p>
<p>(2) the &quot;scalar&quot; keyword is not needed, because the third parameter is in SCALAR context. You may also pass &quot; \@files &quot; there, because ARRAYs will be converted into their length. A HASH will be converted into the number of keys in the HASH.</p>
<p>(3) you could also simply pass a reference to the ARRAY: it will take the length as counter. With a HASH, it will count the number of keys.</p>
<p>(4) the &quot;scalar&quot; keyword is required here, because it is LIST context: otherwise all filenames will be filled-in as parameters to &quot;__xn()&quot;. See below for the available &quot;_count&quot; value, to see how the &quot;nr_files&quot; parameter can disappear.</p>

<pre>  print __xn&quot;directory {dir} contains one file&quot;,
            &quot;directory {dir} contains {_count} files&quot;,
            \@files, dir =&gt; $dir;
</pre>
<p>Some languages need more than two translations based on the counter. This is solved by the translation table definition. The two msgids give here are simply the fallback, when there is not translation table active.</p>
<p><i>Interpolation with String::Print</i></p>
<p>There is no way of checking beforehand whether you have provided all required values, to be interpolated in the translated string.</p>
<p>This Log::Report::Message uses String::Print to handle formatted strings. On object of that module is hidden in the logic of &quot;__x()&quot; and friends.</p>
<p>String::Print is a very capable format string processor, and you should really <b>read its manual</b> page to see how it can help you. It would be possible to support an other formatter (pretty simple even), but this is not (yet) supported.</p>
<p>» Example: using format features</p>

<pre>  # This tries to display the $param as useful and safe as possible,
  # where you have totally no idea what its contents is.
  error __x&quot;illegal parameter {p UNKNOWN}.&quot;, p =&gt; $param;
  # ---&gt; &quot;illegal parameter 'accidentally passed text'.&quot;
  # ---&gt; &quot;illegal parameter Unexpected::Object::Type.&quot;
  # fault() adds &quot;: $!&quot;, with $! translated when configured.
  open my($fh), &quot;&lt;:encoding(utf-8)&quot;, $filename
         or fault __x&quot;cannot read {file}&quot;, file =&gt; $filename;
  # Auto-abbreviation
  trace __x&quot;first lines: '{text EL}'\n&quot;, text =&gt; $t;
  # ---&gt; &quot;first lines: 'This text is long, we sho⋯'.\n&quot;
  trace __x&quot;first lines: {text CHOP}\n&quot;, text =&gt; $t;
  # ---&gt; &quot;This text is long, we [+3712 chars]\n&quot;
  info __x&quot;file {file} size {size BYTES}\n&quot;, file =&gt; $fn, size =&gt; -s $fn;
  # --&gt; &quot;/etc/passwd size 23kB\n&quot;
  # HASH or object values
  print __x&quot;Name: {user.first} {user.surname}\n&quot;, user =&gt; $login;
</pre>
<p>There are more nice standard interpolation modifiers, and you can add your own. Besides, you can add serializers which determine how objects are inlined.</p> <h3>Automatic parameters</h3>
<p>Besides the parameters which you specify yourself, Log::Report will add a few which can also be interpolated. The all start with an underscore (&quot;_&quot;). These are collected when this Message object is instantiated, see the %options of <b>new()</b>. These parameters have a purpose, but you are also permitted tp interpolate them in your message. This may simplify your coding.</p>
<p>The useful names are:</p>
<dl> 
<dt>_msgid</dt> 
<dd>The MSGID as provided with Log::Report::__() and Log::Report::_<b>_x()</b></dd> 
<dt>_plural, _count</dt> 
<dd>The plural (second) msgid, respectively the counter value as used with Log::Report::_<b>_n()</b> and Log::Report::_<b>_nx()</b></dd> 
<dt>_textdomain</dt> 
<dd>The label of the textdomain in which the translation takes place.</dd> 
<dt>_join</dt> 
<dd>The string which is used between elements of an ARRAY, when it gets interpolated in a single field.</dd> 
<dt>_tags</dt> 
<dd>[1.44] Tags are to be used to group exceptions, and can be queried with <b>taggedWith()</b>, <b>Log::Report::Exception::taggedWith()</b>, or Log::Report::Dispatcher::Try::wasFatal(tag).</dd>
</dl>
<p>» Example: using the _count</p>
<p>With Locale::TextDomain, you have to do</p>

<pre>  use Locale::TextDomain;
  print __nx(
     &quot;One file has been deleted.\n&quot;,
     &quot;{num} files have been deleted.\n&quot;,
     $num_files,
     num =&gt; $num_files,
  );
</pre>
<p>With &quot;Log::Report&quot;, you can do</p>

<pre>  use Log::Report;
  print __nx(
     &quot;One file has been deleted.\n&quot;,
     &quot;{_count} files have been deleted.\n&quot;,
     $num_files,
  );
</pre>
<p>Of course, you need to be aware that the name used to reference the counter is fixed to &quot;_count&quot;. The first example works as well, but is more verbose.</p>
<p><i>Handling white-spaces</i></p>
<p>In above examples, the msgid and plural form have a trailing new-line. In general, it is much easier to write</p>

<pre>  print __x&quot;Hello, World!\n&quot;;
</pre>
<p>than</p>

<pre>  print __x(&quot;Hello, World!&quot;) . &quot;\n&quot;;
</pre>
<p>For the translation tables, however, that trailing new-line is &quot;ignorable information&quot;; it is an layout issue, not a translation issue.</p>
<p>Therefore, the first form will automatically be translated into the second. All leading and trailing white-space (blanks, new-lines, tabs, ...) are removed from the msgid before the look-up, and then added to the translated string.</p>
<p>Leading and trailing white-space on the plural form will also be removed. However, after translation the spacing of the msgid will be used.</p>
<p><i>Avoiding repetative translations</i></p>
<p>This way of translating is somewhat expensive, because an object to handle the &quot;Log::Report::__x()&quot; is created each time.</p>

<pre>  for my $i (1..100_000)
  {   print __x &quot;Hello World {i}\n&quot;, i =&gt; $i;
  }
</pre>
<p>The suggestion that Locale::TextDomain makes to improve performance, is to get the translation outside the loop, which only works without interpolation:</p>

<pre>  use Locale::TextDomain;
  my $i = 42;
  my $s = __x(&quot;Hello World {i}\n&quot;, i =&gt; $i);
  foreach $i (1..100_000)
  {   print $s;
  }
</pre>
<p><b>Oops,</b> not what you mean because the first value of $i is captured in the initial message object. With Log::Report, you can do it (except when you use contexts)</p>

<pre>  use Log::Report;
  my $i;
  my $s = __x(&quot;Hello World {i}\n&quot;, i =&gt; \$i);
  foreach $i (1..100_000)
  {   print $s;
  }
</pre>
<p>Mind you not to write: &quot;for my $i&quot; in above case!!!!</p>
<p>You can also write an incomplete translation:</p>

<pre>  use Log::Report;
  my $s = __x &quot;Hello World {i}\n&quot;;
  foreach my $i (1..100_000)
  {   print $s-&gt;(i =&gt; $i);
  }
</pre>
<p>In either case, the translation will be looked-up only once.</p> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
