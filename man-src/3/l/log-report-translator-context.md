---
title: "Log::Report::Translator::Context(3)"
name: "log-report-translator-context"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-translator-context/"
description: "Log::Report::Translator::Context – handle translation contexts"
---

<p>Log::Report::Translator::Context – handle translation contexts</p> <h2>SYNOPSIS</h2>
<pre><code>  # usually, the context information is in a separate file
  textdomain 'my-domain',
    config =&gt; $filename;</code></pre><h2>DESCRIPTION</h2>
<p>[Added in Log::Report v1.00] The &quot;contexts&quot; concept in (GNU's version of) gettext, has a very restricted purpose: to separate two (accidental) uses of the same message-id, under different circumstances. The same msgid may translated diffently in one file or the other.</p>
<p>For instance, two libraries used in the same application, or two componentent within a single library both want to used the same default text (which usually is very short)</p>

<pre>  char * t1 = pgettext('interface', 'None');
  char * t2 = pgettext('selections', 'None');
</pre>
<p>Some translation setups use the library name consequently as msgctxt. But, the name &quot;context&quot; is pretending much more power than the gettext libraries are capable of: it usually only behaves like a namespace.</p>
<p>For Log::Report, the power of &quot;context&quot; is extended with selecting between alternatives for the use of a msgid <b>on the same spot</b>.</p>
<p>For instance, the gender of the user of the website determines whether `he' or `she' needs to be used in the translation. In this example, the gender is set as context keyword in the message:</p>

<pre>  my ($name, $sex) = ('Jack', 'male');
  print __x&quot;{name&lt;gender} found his key&quot;, name =&gt; $name,
    _context =&gt; &quot;gender=$sex&quot;;
</pre> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>   <pre> -Option--Default
  rules   {}
    </pre> </dd>
</dl> <dl> 
<dt>rules =&gt; HASH</dt> 

</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>rules</b>()</dt> 
<dd>Returns a HASH to the simplified context maps.</dd>
</dl> <h3>Action</h3>
<dl> 
<dt>$obj-&gt;<b>ctxtFor</b>( $message, $lang, [$context] )</dt> 
<dd>Returns a pair of the MSGID stripped from context markup, and the context evaluated into the msgctxt string. The $message is a Log::Report::Message object. The $context is the default context for a certain textdomain.  <pre>  my ($msgid, $msgctxt) = $context-&gt;ctxtFor($msg, $lang, $context);
    </pre> </dd> 
<dt>$obj-&gt;<b>expand</b>($msgid, $language, %options)</dt> 
<dd>Expand the context settings into all possible combinations which need translations in the PO file. This may depend on the $language. The $msgid is used in error messages.</dd> 
<dt>$any-&gt;<b>needDecode</b>($source, STRING|ARRAY|HASH|PAIRS)</dt> 
<dd>Converts the context settings passed with the MSGID, into a &quot;HASH&quot; which will be matched to the context providers.</dd>
</dl> <h2>DETAILS</h2>
<p>The &quot;contexts&quot; concept in (GNU's version of) gettext, has a very restricted purpose: to separate two (accidental) uses of the same message-id, under different circumstances. The same msgid may translated diffently in one file or the other.</p>
<p>For instance, two libraries used in the same application, or two componentent within a single library both want to used the same default text (which usually is very short)</p>

<pre>  char * t1 = pgettext('interface', 'None');
  char * t2 = pgettext('selections', 'None');
</pre>
<p>Some translation setups use the library name consequently as msgctxt. But, the name &quot;context&quot; is pretending much more power than the gettext libraries are capable of: it usually only behaves like a namespace.</p> <h3>Contexts in Log::Report</h3>
<p>For Log::Report, the power of &quot;context&quot; is extended with selecting between alternatives for the use of a msgid <b>on the same spot</b>.</p>
<p>For instance, the gender of the user of the website determines whether `he' or `she' needs to be used in the translation. In this example, the gender is set as context keyword in the message:</p>

<pre>  my ($name, $sex) = ('Jack', 'male');
  print __x&quot;{name&lt;gender} found his key&quot;, name =&gt; $name,
    _context =&gt; &quot;gender=$sex&quot;;
</pre>
<p>This would also be possible in traditional gettext, although probably rarely used. A complication is that the scripts to maintain the po tables are not too smart; do not understand complex code constructs. Probably this would beed needed:</p>

<pre>  if(sex==MALE)
  {   printf pgettext('male', &quot;%s found his key\n&quot;, name);
  }
  else
  {   printf pgettext('female', &quot;%s found her key\n&quot;, name);
  }
</pre> <h3>Using context_rules</h3>
<p>In Log::Report's extended concept of &quot;contexts&quot;, you can select between multiple translations for the same msgid, when they</p>
<ul> <li>appear with different purpose (like gnu's concept of contexts)</li> <li>need alternative translation sets <b>on the same spot</b></li> <li>interpolate global parameters in messages</li>
</ul>
<p>In the standard gettext set-up, some msgid may accidentally collide between two different uses. For instance, whether you translate the word &quot;Open&quot; in the menu for &quot;Files&quot; to mean &quot;open a file&quot;, and the word &quot;Open&quot; in the status display meaning &quot;the file is open&quot;. In some languages, these translations may differ. Using a msgctxt keyword will cause the same msgid to appear twice in the PO-file.</p>
<p>But, there is a much broader need for context sensitive translations, which is not in the provided by standard gettext: environmental information or parameters may influence the translation more than simply solvable by inserted parameters.</p>
<p>For instance, the gender of the user of the website determines whether `he' or `she' needs to be used. In this example, the gender is set as context keyword in the message:</p>

<pre>  $name = 'Jack';
  print __x&quot;{name} found her key&quot;, name =&gt; $name;
</pre>
<p>You may try to solve this via:</p>

<pre>  my ($name, $gender) = ('Jack', 'male');
  print __x&quot;{name} found {personal} key&quot;, name =&gt; $name,
    personal =&gt; ($gender eq 'male' ? 'his' : 'her');    # No!
</pre>
<p>This does not translate! For one, you would need to translate &quot;his&quot; and &quot;her&quot; to the language as well. But in some languages, the differences between addressed genders have more impact on the whole sentence.</p>
<p>So, Log::Report translations add extra syntax:</p>

<pre>  my ($name, $gender) = ('Jack', 'male');
  print __x&quot;{name&lt;gender} found her key&quot;, name =&gt; $name,
    _context =&gt; &quot;gender=$gender&quot;;
</pre>
<p>The &quot;gender&quot; marking tells the translation table builder (xgettext-perl) and the translation handler that there is a context active.</p>
<p>Now, the English PO-file has</p>

<pre>  # gender alternatives 'male' and 'female'
  msgctxt &quot;gender=male&quot;
  msgid  &quot;{name} found his key&quot;
  msgstr &quot;{name} found his key&quot;
  msgctxt &quot;gender=female&quot;
  msgid   &quot;{name} found his key&quot;
  msgstr  &quot;{name} found her key&quot;
</pre>
<p>To make this work, both the application and the &quot;xgettext-perl&quot; script must share information to understand which genders are available. See the section on &quot;Configuration&quot; below.</p>
<p>Another example:</p>

<pre>  print __x&quot;greetings{&lt;style}&quot;;
  # style alternatives 'formal' and 'informal'
  msgctxt &quot;style=formal&quot;
  msgid   &quot;greetings&quot;
  msgstr  &quot;Dear Sir/Madam,&quot;
  msgctxt &quot;style=informal&quot;
  msgid   &quot;greetings&quot;
  msgstr  &quot;Hey buddy,&quot;
</pre>
<p>As can be seen, the '&lt;style' marking may be added inside the '{}' of a filled-in parameter, or may appear on its own. These markings are removed from the msgid in the PO file, so that you may freely add them to the strings used in your program without disturbing existing translations.</p>
<p><i>Specifying the context per Message</i></p>
<p>You need to specify the context at each message which is influenced by the context. This can be a comma separated list of words, an ARRAY, or a HASH:</p>

<pre>  _context =&gt; 'gender=male'
  _context =&gt; 'gender=male,agegroup=adult,married=yes'
  _context =&gt; [ 'gender=male', 'agegroup=adult', 'married=yes']
  _context =&gt; [ qw/gender=male agegroup=adult married=yes/ ]
  my @context = (qw/gender=male agegroup=adult married=yes/);
  _context =&gt; \@context;
</pre>
<p>Probably the <br/> my %context = (gender =&gt; 'male', agegroup =&gt; 'adult', married =&gt; 'yes'); <br/> my %context = qw/gender male agegroup adult married yes/; <br/> _context =&gt; \%context;</p>
<p>Standard gettext only allows a single keyword (=string) &quot;Log::Report&quot; permits you to set-up a context for a whole text-domain, which means that multiple context rules may be active at any moment.</p>
<p><i>Global parameters</i></p>
<p>You can use contexts to set global interpolation parameters. For instance, running a pure perl webserver, you may serve multiple domains. Some of the log messages may need to show that domain name. Of course, you can collect (or pass on) the hostname when throwing the error... something like this:</p>

<pre>  # can I access $vhost easily?
  error __x&quot;For {host}, login failed for {user}&quot;,
        host =&gt; $vhost-&gt;name, user =&gt; $user;
</pre>
<p>Via contexts:</p>

<pre>  # when you know the vhost: (max once per request)
  textdomain-&gt;setContext(host =&gt; $vhost-&gt;name);  # or updateContext
  # until you reconfigure the context
  error __x&quot;For {_context.host}, login failed for {user}&quot;, user =&gt; $user;
</pre>
<p>The context values are always available for interpolation.</p>
<p><i>Specifying the context per Domain</i></p>
<p>Above examples are to be specified per message. You may also set a default. The top of your modules set the text-domain (name of the translation table) for all strings found in those files. In this case, for instance &quot;webpages&quot;</p>

<pre>  # Log::Report::textdomain()
  (textdomain 'webpages')-&gt;setContext(%context);
</pre>
<p>This context is used as defaults, the &quot;_context&quot; attribute used by strings are overruling these.</p>
<p><i>The msgctxt</i></p>
<p>The gnutext implementation of the context is very simple. This is to be expected from a library written in C. The msgctxt alternatives are matched against the context keywords of the message. In all or none of the alternatives match, then just a random translation is chosen.</p>
<p>In the simplest form, the msgctxt field contains a single keyword (not containing a comma).</p>

<pre>  msgctxt &quot;gender=male&quot;
</pre>
<p>But you can do more. <b>Be warned</b> that most (all?) existing tools which smartly edit PO-files do not understand these constructs: they see the msgctxt as dump string without meaning.</p>

<pre>  msgctxt &quot;agegroup=baby,agegroup=grandparent&quot; # baby OR grandparent
  msgctxt &quot;gender=male agegroup=adult&quot;         # both male AND adult
</pre>
<p>So, a comma separated list of alternatives. If any matches, then the rule is selected.</p>
<p><i>Configuration</i></p>
<p>The tools which handle translations expect the msgctxt to be static. For instance, contain a filename where the string is used to disambigue accidental collissions of the use of the same msgid for different purposes.</p>
<p>Now, we have designed far more flexible contexts. We need to generate all possible msgctxt values while extracting msgids to update the PO-files. Therefore, we need a map-file.</p>
<p>The context maps are included in a configuration file which is passed to xgettext-perl and to the program which uses contexts. See <b>Log::Report::Domain::readConfig()</b>.</p>
<p>Example of such configuration file: (JSON syntax and Perl syntax)</p>

<pre>  === JSON ===                    ==== Perl ==   =
 {{
     &quot;context_rules&quot; : {             context_rules =&gt; {
        &quot;gender&quot; : [                    gender =&gt; [
           &quot;male&quot;,                         'male',
           &quot;female&quot;                        'female'
        ]                               ]
     }                               }
  }                               }
</pre>
<p>or</p>

<pre>  {                               {
     &quot;context_rules&quot; : {             context_rules =&gt; {
        &quot;gender&quot; : {                    gender =&gt; {
           &quot;alternatives&quot; : [              alternatives =&gt; [
              &quot;male&quot;,                         'male',
              &quot;female&quot;,                       'female',
              &quot;unknown&quot;                       'unknown'
           ]                               ]
           ... more config for 'gender'    ...
        }                                }
     }                               }
  }                               }
</pre>
<p>As &quot;alternatives&quot;, we list the alternatives as known by the application internals. Each msgid which contains a &quot;{&lt;gender}&quot; mark will be replicated three times, in each language table. Each copy will be marked with a different value from &quot;alternatives&quot;.</p>
<p>However, languages differ. For instance, in some language we may address the &quot;unknown&quot; gender as being a male person. In other languages, the translation can express this &quot;unknown&quot; personality. To get this to work, you can use the &quot;msgctxt&quot; construct.</p>
<p>The default &quot;msgctxt&quot;, as used in the previous example, is simply mapping the alternatives directly on msgctxt values which are the same:</p>

<pre>  {                                { context_rules =&gt;
   &quot;context_rules&quot; : {                { gender =&gt;
      &quot;gender&quot; : {                      { default =&gt; { qw/
         &quot;default&quot; : {                      female  female
            &quot;female&quot; : &quot;female&quot;,            male    male
            &quot;male&quot; : &quot;male&quot;                 unknown male / }
            &quot;unknown&quot; : &quot;male&quot;,         , 'nl,de' =&gt; { qw/
         },                                 unknown x    / }
         &quot;nl,de&quot; : {
            &quot;unknown&quot; : &quot;x&quot;
         }                              }
       ... more configuration ...
       }
    ... more context rules ...
    }                                 }
  }                                }
</pre>
<p>By default, there will only be two msgid copies in a language file, because at run-time the &quot;unknown&quot; is mapped on &quot;male&quot;. An exception for the Dutch (nl*) and German (de*) tables, which apparently support the third gender.</p>
<p>If you are not interested for a certain tag, then put it on 'IGNORE' as default or for your language.</p>

<pre>  &quot;default&quot; : &quot;IGNORE&quot;,           default =&gt; 'IGNORE'
  &quot;nl&quot;: &quot;IGNORE&quot;                  nl =&gt; 'IGNORE'
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: no context definition for `$tag' in `$msgid'</dt> 
<dd>Cast by ctxtFor()</dd> 
<dt>Warning: no value for tag `$tag' in the context</dt> 
<dd>Cast by ctxtFor()</dd> 
<dt>Error: tags value must have form `a=b', found `$this' in `$source'</dt> 
<dd>Cast by needDecode()</dd> 
<dt>Warning: unknown alternative `$alt' for tag `$tag' in context of `$msgid'</dt> 
<dd>Cast by ctxtFor()</dd> 
<dt>Error: unknown context tag '$tag' used in '$msgid'</dt> 
<dd>Cast by expand()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
