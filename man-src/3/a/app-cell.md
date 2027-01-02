---
title: "App::CELL(3)"
name: "app-cell"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell/"
description: "App::CELL – Configuration, Error-handling, Localization, and Logging"
---

<p>App::CELL – Configuration, Error-handling, Localization, and Logging</p> <h2>VERSION</h2>
<p>Version 0.231</p> <h2>SYNOPSIS</h2>
<pre><code>    # imagine you have a script/app called 'foo' . . . 
    use Log::Any::Adapter ( 'File', "/var/tmp/foo.log" );
    use App::CELL qw( $CELL $log $meta $site );
    # load config params and messages from sitedir
    my $status = $CELL-&gt;load( sitedir =&gt; '/etc/foo' );
    return $status unless $status-&gt;ok;
    # set appname to FOO_APPNAME (a config param just loaded from sitedir)
    $CELL-&gt;appname( $CELL-&gt;FOO_APPNAME || "foo" );
    # write to the log
    $log-&gt;notice("Configuration loaded from /etc/foo");
    # get value of site configuration parameter FOO_PARAM
    my $val = $site-&gt;FOO_PARAM;
    # get a list of all supported languages
    my @supp_lang = $CELL-&gt;supported_languages;
    # determine if a language is supported
    print "sk supported" if $CELL-&gt;language_supported('sk');
    # get message object and text in default language
    $status = $CELL-&gt;msg('FOO_INFO_MSG');
    my $fmsg = $status-&gt;payload if $status-&gt;ok;
    my $text = $fmsg-&gt;text;
    # get message object and text in default language
    # (message that takes arguments)
    $fmsg = $CELL-&gt;msg('BAR_ARGS_MSG', "arg1", "arg2");
    print $fmsg-&gt;text, "\n";
    # get text of message in a different language
    my $sk_text = $fmsg-&gt;lang('sk')-&gt;text;</code></pre><h2>DESCRIPTION</h2>
<p>This is the top-level module of App::CELL, the Configuration, Error-handling, Localization, and Logging framework for applications (or scripts) written in Perl.</p>
<p>For details, read the POD in the App::CELL distro. For an introduction, read App::CELL::Guide.</p> <h2>EXPORTS</h2>
<p>This module provides the following exports:</p>
<dl> 
<dt>$CELL - App::CELL singleton object</dt> 
 
<dt>$log - App::CELL::Log singleton object</dt> 
 
<dt>$meta - App::CELL::Config singleton object</dt> 
 
<dt>$core - App::CELL::Config singleton object</dt> 
 
<dt>$site - App::CELL::Config singleton object</dt> 

</dl> <h2>METHODS</h2> <h3>appname</h3>
<p>If no argument is given, returns the &quot;appname&quot; -- i.e. the name of the application or script that is using App::CELL for its configuration, error handling, etc.</p>
<p>If an argument is given, assumes that it denotes the desired &quot;appname&quot; and sets it. Also initializes the logger.</p> <h3>enviro</h3>
<p>Get the &quot;enviro&quot; attribute, i.e. the name of the environment variable containing the sitedir</p> <h3>loaded</h3>
<p>Get the current load status, which can be any of the following: <br/> 0 nothing loaded yet <br/> 'SHARE' sharedir loaded <br/> 'BOTH' sharedir _and_ sitedir loaded</p> <h3>sharedir</h3>
<p>Get the &quot;sharedir&quot; attribute, i.e. the full path of the site configuration directory (available only after sharedir has been successfully loaded)</p> <h3>sitedir</h3>
<p>Get the &quot;sitedir&quot; attribute, i.e. the full path of the site configuration directory (available only after sitedir has been successfully loaded)</p> <h3>supported_languages</h3>
<p>Get list of supported languages. Equivalent to:</p>

<pre>    $site-&gt;CELL_SUPP_LANG || [ 'en ]
</pre> <h3>language_supported</h3>
<p>Determine if a given language is supported.</p> <h3>&quot;load&quot;</h3>
<p>Attempt to load messages and configuration parameters from the sharedir and, possibly, the sitedir as well.</p>
<p>Takes: a PARAMHASH that should include at least one of &quot;enviro&quot; or &quot;sitedir&quot; (if both are given, &quot;enviro&quot; takes precedence with &quot;sitedir&quot; as a fallback). The PARAMHASH can also include a &quot;verbose&quot; parameter which, when set to a true value, causes the load routine to log more verbosely.</p>
<p>Returns: an &quot;App::CELL::Status&quot; object, which could be any of the following: <br/> OK success <br/> WARN previous call already succeeded, nothing to do <br/> ERR failure</p>
<p>On success, it also sets the &quot;CELL_META_START_DATETIME&quot; meta parameter.</p> <h3>Status constructors</h3>
<p>The following &quot;factory&quot; makes a bunch of status constructor methods (wrappers for App::CELL::Status-&gt;new )</p>
<p><i>status_crit</i></p>
<p>Constructor for 'CRIT' status objects</p>
<p><i>status_critical</i></p>
<p>Constructor for 'CRIT' status objects</p>
<p><i>status_debug</i></p>
<p>Constructor for 'DEBUG' status objects</p>
<p><i>status_emergency</i></p>
<p>Constructor for 'DEBUG' status objects</p>
<p><i>status_err</i></p>
<p>Constructor for 'ERR' status objects</p>
<p><i>status_error</i></p>
<p>Constructor for 'ERR' status objects</p>
<p><i>status_fatal</i></p>
<p>Constructor for 'FATAL' status objects</p>
<p><i>status_info</i></p>
<p>Constructor for 'INFO' status objects</p>
<p><i>status_inform</i></p>
<p>Constructor for 'INFORM' status objects</p>
<p><i>status_not_ok</i></p>
<p>Constructor for 'NOT_OK' status objects</p>
<p><i>status_notice</i></p>
<p>Constructor for 'NOTICE' status objects</p>
<p><i>status_ok</i></p>
<p>Constructor for 'OK' status objects</p>
<p><i>status_trace</i></p>
<p>Constructor for 'TRACE' status objects</p>
<p><i>status_warn</i></p>
<p>Constructor for 'WARN' status objects</p>
<p><i>status_warning</i></p>
<p>Constructor for 'WARNING' status objects</p> <h3>msg</h3>
<p>Construct a message object (wrapper for App::CELL::Message::new)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2014-2020, SUSE LLC</p>
<p>All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>3. Neither the name of SUSE LLC nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
