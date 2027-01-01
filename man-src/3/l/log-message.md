---
title: "Log::Message(3)"
name: "log-message"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-message/"
description: "Log::Message – A generic message storing mechanism;"
---

<p>Log::Message – A generic message storing mechanism;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Message private =&gt; 0, config =&gt; '/our/cf_file';
    my $log = Log::Message-&gt;new(    private =&gt; 1,
                                    level   =&gt; 'log',
                                    config  =&gt; '/my/cf_file',
                               );
    $log-&gt;store('this is my first message');
    $log-&gt;store(    message =&gt; 'message #2',
                    tag     =&gt; 'MY_TAG',
                    level   =&gt; 'carp',
                    extra   =&gt; ['this is an argument to the handler'],
               );
    my @last_five_items = $log-&gt;retrieve(5);
    my @items = $log-&gt;retrieve( tag     =&gt; qr/my_tag/i,
                                message =&gt; qr/\d/,
                                remove  =&gt; 1,
                              );
    my @items = $log-&gt;final( level =&gt; qr/carp/, amount =&gt; 2 );
    my $first_error = $log-&gt;first()
    # croak with the last error on the stack
    $log-&gt;final-&gt;croak;
    # empty the stack
    $log-&gt;flush();</code></pre><h2>DESCRIPTION</h2>
<p>Log::Message is a generic message storage mechanism. It allows you to store messages on a stack -- either shared or private -- and assign meta-data to it. Some meta-data will automatically be added for you, like a timestamp and a stack trace, but some can be filled in by the user, like a tag by which to identify it or group it, and a level at which to handle the message (for example, log it, or die with it)</p>
<p>Log::Message also provides a powerful way of searching through items by regexes on messages, tags and level.</p> <h2>Hierarchy</h2>
<p>There are 4 modules of interest when dealing with the Log::Message::* modules:</p>
<dl> 
<dt>Log::Message</dt> 
<dd>Log::Message provides a few methods to manipulate the stack it keeps. It has the option of keeping either a private or a public stack. More on this below.</dd> 
<dt>Log::Message::Item</dt> 
<dd>These are individual message items, which are objects that contain the user message as well as the meta-data described above. See the Log::Message::Item manpage to see how to extract this meta-data and how to work with the Item objects. You should never need to create your own Item objects, but knowing about their methods and accessors is important if you want to write your own handlers. (See below)</dd> 
<dt>Log::Message::Handlers</dt> 
<dd>These are a collection of handlers that will be called for a level that is used on a Log::Message::Item object. For example, if a message is logged with the 'carp' level, the 'carp' handler from Log::Message::Handlers will be called. See the Log::Message::Handlers manpage for more explanation about how handlers work, which one are available and how to create your own.</dd> 
<dt>Log::Message::Config</dt> 
<dd>Per Log::Message object, there is a configuration required that will fill in defaults if the user did not specify arguments to override them (like for example what tag will be set if none was provided), Log::Message::Config handles the creation of these configurations. <p>Configuration can be specified in 4 ways:</p> </dd>
</dl> <ul> <li>As a configuration file when you &quot;use Log::Message&quot;</li> <li>As arguments when you &quot;use Log::Message&quot;</li> <li>As a configuration file when you create a new Log::Message object. (The config will then only apply to that object if you marked it as private)</li> <li>As arguments when you create a new Log::Message object. <p>You should never need to use the Log::Message::Config module yourself, as this is transparently done by Log::Message, but its manpage does provide an explanation of how you can create a config file.</p> </li>
</ul>  <h2>Options</h2>
<p>When using Log::Message, or creating a new Log::Message object, you can supply various options to alter its behaviour. Of course, there are sensible defaults should you choose to omit these options.</p>
<p>Below an explanation of all the options and how they work.</p>
<dl> 
<dt>config</dt> 
<dd>The path to a configuration file to be read. See the manpage of Log::Message::Config for the required format <p>These options will be overridden by any explicit arguments passed.</p> </dd> 
<dt>private</dt> 
<dd>Whether to create, by default, private or shared objects. If you choose to create shared objects, all Log::Message objects will use the same stack. <p>This means that even though every module may make its own $log object they will still be sharing the same error stack on which they are putting errors and from which they are retrieving.</p> <p>This can be useful in big projects.</p> <p>If you choose to create a private object, then the stack will of course be private to this object, but it will still fall back to the shared config should no private config or overriding arguments be provided.</p> </dd> 
<dt>verbose</dt> 
<dd>Log::Message makes use of another module to validate its arguments, which is called Params::Check, which is a lightweight, yet powerful input checker and parser. (See the Params::Check manpage for details). <p>The verbose setting will control whether this module will generate warnings if something improper is passed as input, or merely silently returns undef, at which point Log::Message will generate a warning.</p> <p>It's best to just leave this at its default value, which is '1'</p> </dd> 
<dt>tag</dt> 
<dd>The tag to add to messages if none was provided. If neither your config, nor any specific arguments supply a tag, then Log::Message will set it to 'NONE' <p>Tags are useful for searching on or grouping by. For example, you could tag all the messages you want to go to the user as 'USER ERROR' and all those that are only debug information with 'DEBUG'.</p> <p>At the end of your program, you could then print all the ones tagged 'USER ERROR' to STDOUT, and those marked 'DEBUG' to a log file.</p> </dd> 
<dt>level</dt> 
<dd>&quot;level&quot; describes what action to take when a message is logged. Just like &quot;tag&quot;, Log::Message will provide a default (which is 'log') if neither your config file, nor any explicit arguments are given to override it. <p>See the Log::Message::Handlers manpage to see what handlers are available by default and what they do, as well as to how to add your own handlers.</p> </dd> 
<dt>remove</dt> 
<dd>This indicates whether or not to automatically remove the messages from the stack when you've retrieved them. The default setting provided by Log::Message is '0': do not remove.</dd> 
<dt>chrono</dt> 
<dd>This indicates whether messages should always be fetched in chronological order or not. This simply means that you can choose whether, when retrieving items, the item most recently added should be returned first, or the one that had been added most long ago. <p>The default is to return the newest ones first</p> </dd>
</dl> <h2>Methods</h2> <h3>new</h3>
<p>This creates a new Log::Message object; The parameters it takes are described in the &quot;Options&quot; section below and let it just be repeated that you can use these options like this:</p>

<pre>    my $log = Log::Message-&gt;new( %options );
</pre>
<p>as well as during &quot;use&quot; time, like this:</p>

<pre>    use Log::Message option1 =&gt; value, option2 =&gt; value
</pre>
<p>There are but 3 rules to keep in mind:</p>
<ul> <li>Provided arguments take precedence over a configuration file.</li> <li>Arguments to new take precedence over options provided at &quot;use&quot; time</li> <li>An object marked private will always have an empty stack to begin with</li>
</ul> <h3>store</h3>
<p>This will create a new Item object and store it on the stack.</p>
<p>Possible arguments you can give to it are:</p>
<dl> 
<dt>message</dt> 
<dd>This is the only argument that is required. If no other arguments are given, you may even leave off the &quot;message&quot; key. The argument will then automatically be assumed to be the message.</dd> 
<dt>tag</dt> 
<dd>The tag to add to this message. If not provided, Log::Message will look in your configuration for one.</dd> 
<dt>level</dt> 
<dd>The level at which this message should be handled. If not provided, Log::Message will look in your configuration for one.</dd> 
<dt>extra</dt> 
<dd>This is an array ref with arguments passed to the handler for this message, when it is called from <b>store()</b>; <p>The handler will receive them as a normal list</p> </dd>
</dl>
<p><b>store()</b> will return true upon success and undef upon failure, as well as issue a warning as to why it failed.</p> <h3>retrieve</h3>
<p>This will retrieve all message items matching the criteria specified from the stack.</p>
<p>Here are the criteria you can discriminate on:</p>
<dl> 
<dt>tag</dt> 
<dd>A regex to which the tag must adhere. For example &quot;qr/\w/&quot;.</dd> 
<dt>level</dt> 
<dd>A regex to which the level must adhere.</dd> 
<dt>message</dt> 
<dd>A regex to which the message must adhere.</dd> 
<dt>amount</dt> 
<dd>Maximum amount of errors to return</dd> 
<dt>chrono</dt> 
<dd>Return in chronological order, or not?</dd> 
<dt>remove</dt> 
<dd>Remove items from the stack upon retrieval?</dd>
</dl>
<p>In scalar context it will return the first item matching your criteria and in list context, it will return all of them.</p>
<p>If an error occurs while retrieving, a warning will be issued and undef will be returned.</p> <h3>first</h3>
<p>This is a shortcut for retrieving the first item(s) stored on the stack. It will default to only retrieving one if called with no arguments, and will always return results in chronological order.</p>
<p>If you only supply one argument, it is assumed to be the amount you wish returned.</p>
<p>Furthermore, it can take the same arguments as &quot;retrieve&quot; can.</p> <h3>last</h3>
<p>This is a shortcut for retrieving the last item(s) stored on the stack. It will default to only retrieving one if called with no arguments, and will always return results in reverse chronological order.</p>
<p>If you only supply one argument, it is assumed to be the amount you wish returned.</p>
<p>Furthermore, it can take the same arguments as &quot;retrieve&quot; can.</p> <h3>flush</h3>
<p>This removes all items from the stack and returns them to the caller</p> <h2>SEE ALSO</h2>
<p>Log::Message::Item, Log::Message::Handlers, Log::Message::Config</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>Acknowledgements</h2>
<p>Thanks to Ann Barcomb for her suggestions.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2002 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
