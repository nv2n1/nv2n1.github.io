---
title: "App::CELL::Message(3)"
name: "app-cell-message"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-message/"
description: "App::CELL::Message – handle messages the user might see"
---

<p>App::CELL::Message – handle messages the user might see</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Message;
    # server messages: pass message code only, message text
    # will be localized to the site default language, if 
    # assertainable, or, failing that, in English
    my $message = App::CELL::Message-&gt;new( code =&gt; 'FOOBAR' )
    # and then we pass $message as an argument to 
    # App::CELL::Status-&gt;new
    # client messages: pass message code and session id,
    # message text will be localized according to the user's language
    # preference setting
    my $message = App::CELL::Message-&gt;new( code =&gt; 'BARBAZ',
                                          session =&gt; $s_obj );
    $msg_to_display = $message-&gt;App::CELL::Message-&gt;text;
    # a message may call for one or more arguments. If so,
    # include an 'args' hash element in the call to 'new':
    args =&gt; [ 'FOO', 'BAR' ]
    # they will be included in the message text via a call to 
    # sprintf</code></pre><h2>EXPORTS AND PUBLIC METHODS</h2>
<p>This module provides the following public functions and methods:</p>
<dl> 
<dt>&quot;new&quot; - construct a &quot;App::CELL::Message&quot; object</dt> 
 
<dt>&quot;text&quot; - get text of an existing object</dt> 
 
<dt>&quot;max_size&quot; - get maximum size of a given message code</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>An App::CELL::Message object is a reference to a hash containing some or all of the following keys (attributes):</p>
<dl> 
<dt>&quot;code&quot; - message code (see below)</dt> 
 
<dt>&quot;text&quot; - message text</dt> 
 
<dt>&quot;error&quot; - error (if any) related to this message</dt> 
 
<dt>&quot;language&quot; - message language (e.g., English)</dt> 
 
<dt>&quot;max_size&quot; - maximum number of characters this message is guaranteed not to exceed (and will be truncated to fit into)</dt> 
 
<dt>&quot;truncated&quot; - boolean value: text has been truncated or not</dt> 

</dl>
<p>The information in the hash is sourced from two places: the $mesg hashref in this module (see &quot;CONSTANTS&quot;) and the SQL database. The former is reserved for &quot;system critical&quot; messages, while the latter contains messages that users will come into contact with on a daily basis. System messages are English-only; only user messages are localizable.</p> <h2>PACKAGE VARIABLES</h2> <h3>$mesg</h3>
<p>The &quot;App::CELL::Message&quot; module stores messages in a package variable, $mesg (which is a hashref).</p> <h3>@supp_lang</h3>
<p>List of supported languages. Set by &quot;$CELL-&gt;load&quot; from the value of CELL_SUPP_LANG</p> <h3>$def_lang</h3>
<p>The defined, or default, language. Set by &quot;$CELL-&gt;load&quot; from the value of CELL_DEF_LANG</p> <h2>FUNCTIONS AND METHODS</h2> <h3>supported_languages</h3>
<p>Get reference to list of supported languages.</p> <h3>language_supported</h3>
<p>Determine if a given language is supported.</p> <h3>default_language</h3>
<p>Return the default language.</p> <h3>new</h3>
<p>Construct a message object. Takes a PARAMHASH containing, at least, a 'code' attribute as well as, optionally, other attributes such as 'args' (a reference to an array of arguments). Returns a status object. If the status is ok, then the message object will be in the payload. See &quot;SYNOPSIS&quot;.</p> <h3>lang</h3>
<p>Clones the message into another language. Returns a status object. On success, the new message object will be in the payload.</p> <h3>stringify</h3>
<p>Generate a string representation of a message object using Data::Dumper.</p> <h3>code</h3>
<p>Accessor method for the 'code' attribute.</p> <h3>args</h3>
<p>Accessor method for the 'args' attribute.</p> <h3>text</h3>
<p>Accessor method for the 'text' attribute. Returns content of 'text' attribute, or &quot;&lt;NO_TEXT&gt;&quot; if it can't find any content.</p>
