---
title: "rivescript(1)"
name: "rivescript"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rivescript/"
description: "rivescript – A command line frontend to the Perl RiveScript interpreter."
---

<p>rivescript – A command line frontend to the Perl RiveScript interpreter.</p> <h2>SYNOPSIS</h2>
<pre><code>  $ rivescript [options] [path to RiveScript documents]</code></pre><h2>DESCRIPTION</h2>
<p>This is a command line front-end to the RiveScript interpreter. This script obsoletes the old &quot;rsdemo&quot;, and can also be used non-interactively by third party programs. To that end, it supports a variety of input/output and session handling methods.</p>
<p>If no RiveScript document path is given, it will default to the example brain that ships with the RiveScript module, which is based on the Eliza bot.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--debug, -d</dt> 
<dd>Enables debug mode. This will print all debug data from RiveScript to your terminal. If you'd like it to log to a file instead, use the &quot;--log&quot; option instead of &quot;--debug&quot;.</dd> 
<dt>--log FILE</dt> 
<dd>Enables debug mode and prints the debug output to &quot;FILE&quot; instead of to your terminal.</dd> 
<dt>--json, -j</dt> 
<dd>Runs &quot;rivescript&quot; in JSON mode, for running the script in a non-interactive way (for example, to use RiveScript in a programming language that doesn't have a native RiveScript library). See &quot;JSON Mode&quot; for details.</dd> 
<dt>--data JSON_DATA</dt> 
<dd>When using the &quot;--json&quot; option, you can provide the JSON input message as a command line argument with the &quot;--data&quot; option. If not provided, then the JSON data will be read from standard input instead. This option is helpful, therefore, if you don't want to open a two-way pipe, but rather pass the message as a command line argument and just read the response from standard output. See &quot;JSON Mode&quot; for more details.</dd> 
<dt>--listen, -l [ADDRESS:]PORT</dt> 
<dd>Runs &quot;rivescript&quot; in TCP mode, for running the script as a server daemon. If an address isn't specified, it will bind to &quot;localhost&quot;. See &quot;TCP Mode&quot; for details.</dd> 
<dt>--strict, --nostrict</dt> 
<dd>Enables strict mode for the RiveScript parser. It's enabled by default, use &quot;--nostrict&quot; to disable it. Strict mode prevents the parser from continuing when it finds a syntax error in the RiveScript documents.</dd> 
<dt>--depth=50</dt> 
<dd>Override the default recursion depth limit. This controls how many times RiveScript will recursively follow redirects to other replies. The default is 50.</dd> 
<dt>--utf8, -u</dt> 
<dd>Use the UTF-8 option in RiveScript. This allows triggers to contain foreign characters and relaxes the filtering of user messages. This is not enabled by default!</dd> 
<dt>--help</dt> 
<dd>Displays this documentation in your terminal.</dd>
</dl> <h2>USAGE</h2> <h3>Interactive Mode</h3>
<p>This is the default mode used when you run &quot;rivescript&quot; without specifying another mode. This mode behaves similarly to the old &quot;rsdemo&quot; script and lets you chat one-on-one with your RiveScript bot.</p>
<p>This mode can be used to test your RiveScript bot. Example:</p>

<pre>  $ rivescript /path/to/rs/files
</pre> <h3>JSON Mode</h3>
<p>This mode should be used when calling from a third party program. In this mode, data that enters and leaves the script are encoded in JSON.</p>
<p>Example:</p>

<pre>  $ rivescript --json /path/to/rs/files
</pre>
<p>The format for incoming JSON data is as follows:</p>

<pre>  {
    &quot;username&quot;: &quot;localuser&quot;,
    &quot;message&quot;:  &quot;Hello bot!&quot;,
    &quot;vars&quot;: {
      &quot;name&quot;: &quot;Aiden&quot;
    }
  }
</pre>
<p>Here, &quot;username&quot; is a unique name for the user, &quot;message&quot; is their message to the bot, and &quot;vars&quot; is a hash of any user variables your program might be keeping track of (such as the user's name and age).</p>
<p>The response from &quot;rivescript&quot; will look like the following:</p>

<pre>  {
    &quot;status&quot;: &quot;ok&quot;,
    &quot;reply&quot;:  &quot;Hello, human!&quot;,
    &quot;vars&quot;: {
      &quot;name&quot;: &quot;Aiden&quot;
    }
  }
</pre>
<p>Here, &quot;status&quot; will be &quot;ok&quot; or &quot;error&quot;, &quot;reply&quot; is the bot's response to your message, and &quot;vars&quot; is a hash of the current variables for the user (so that your program can save them somewhere).</p>
<p><i>Standard Input or Data</i></p>
<p>By default, JSON mode will read from standard input to receive your JSON message. As an alternative to this, you can provide the &quot;--data&quot; option to &quot;rivescript&quot; to present the incoming JSON data as a command line argument.</p>
<p>This may be helpful if you don't want to open a two-way pipe to &quot;rivescript&quot;, and would rather pass your input as a command line argument and simply read the response from standard output.</p>
<p>Example:</p>

<pre>  $ rivescript --json --data '{&quot;username&quot;: &quot;localuser&quot;, &quot;message&quot;: &quot;hello&quot; }' \
    /path/to/rs/files
</pre>
<p>This will cause &quot;rivescript&quot; to print its JSON response to standard output and exit. You can't have a stateful session using this method.</p>
<p><i>End of Message</i></p>
<p>There are two ways you can use the JSON mode: &quot;fire and forget,&quot; or keep a stateful session open.</p>
<p>In &quot;fire and forget,&quot; you open the program, print your JSON input and send the EOF signal, and then &quot;rivescript&quot; sends you the JSON response and exits.</p>
<p>In a stateful session mode, you must send the text &quot;__END__&quot; on a line by itself after you finish sending your JSON data. Then &quot;rivescript&quot; will process it, return its JSON response and then also say &quot;__END__&quot; at the end.</p>
<p>Example:</p>

<pre>  {
    &quot;username&quot;: &quot;localuser&quot;,
    &quot;message&quot;: &quot;Hello bot!&quot;,
    &quot;vars&quot;: {}
  }
  __END__
</pre>
<p>And the response:</p>

<pre>  {
    &quot;status&quot;: &quot;ok&quot;,
    &quot;reply&quot;: &quot;Hello, human!&quot;,
    &quot;vars&quot;: {}
  }
  __END__
</pre>
<p>This way you can reuse the same pipe to send and receive multiple messages.</p> <h3>TCP Mode</h3>
<p>TCP Mode will make &quot;rivescript&quot; listen on a TCP socket for incoming connections. This way you can connect to it from a different program (for example, a CGI script or a program written in a different language).</p>
<p>Example:</p>

<pre>  $ rivescript --listen localhost:2001
</pre>
<p>TCP Mode behaves similarly to &quot;JSON Mode&quot;; the biggest difference is that it will read and write using a TCP socket instead of standard input and output. Unlike JSON Mode, however, TCP Mode <i>always</i> runs in a stateful way (the JSON messages must end with the text &quot;&quot;__END__&quot;&quot; on a line by itself). See &quot;End of Message&quot;.</p>
<p>If the &quot;__END__&quot; line isn't found after 20 lines of text are read from the client, it will give up and send the client an error message (encoded in JSON) and disconnect it.</p> <h2>SEE ALSO</h2>
<p>RiveScript, the Perl RiveScript interpreter.</p> <h2>AUTHOR</h2>
<p>Noah Petherbridge, http://www.kirsle.net</p> <h2>LICENSE</h2>
<pre>  RiveScript - Rendering Intelligence Very Easily
  Copyright (C) 2012 Noah Petherbridge
  
  This program is free software; you can redistribute it and/or modify
  it under the terms of the GNU General Public License as published by
  the Free Software Foundation; either version 2 of the License, or
  (at your option) any later version.
  
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  GNU General Public License for more details.
  
  You should have received a copy of the GNU General Public License
  along with this program; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA
</pre>
