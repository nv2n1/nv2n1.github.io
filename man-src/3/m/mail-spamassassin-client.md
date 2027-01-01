---
title: "Mail::SpamAssassin::Client(3)"
name: "mail-spamassassin-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-client/"
description: "Mail::SpamAssassin::Client – Client for spamd Protocol"
---

<p>Mail::SpamAssassin::Client – Client for spamd Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  my $client = Mail::SpamAssassin::Client-&gt;new({
                                port =&gt; 783,
                                host =&gt; 'localhost',
                                username =&gt; 'someuser'});
  or
  my $client = Mail::SpamAssassin::Client-&gt;new({
                                socketpath =&gt; '/path/to/socket',
                                username =&gt; 'someuser'});
  Optionally takes timeout, which is applied to IO::Socket for the
  initial connection.  If not supplied, it defaults to 30 seconds.
  if ($client-&gt;ping()) {
    print "Ping is ok\n";
  }
  my $result = $client-&gt;process($testmsg);
  if ($result-&gt;{isspam} eq 'True') {
    do something with spam message here
  }</code></pre><h2>DESCRIPTION</h2>
<p>Mail::SpamAssassin::Client is a module which provides a perl implementation of the spamd protocol.</p> <h2>PUBLIC METHODS</h2> <h3>new</h3>
<p>public class (Mail::SpamAssassin::Client) new (\% $args)</p>
<p>Description: This method creates a new Mail::SpamAssassin::Client object.</p> <h3>process</h3>
<p>public instance (\%) process (String $msg)</p>
<p>Description: This method calls the spamd server with the PROCESS command.</p>
<p>The return value is a hash reference containing several pieces of information, if available:</p>
<p>content_length</p>
<p>isspam</p>
<p>score</p>
<p>threshold</p>
<p>message</p>
<p>report</p> <h3>spam_report</h3>
<p>public instance (\%) spam_report (String $msg)</p>
<p>Description: The method implements the report call.</p>
<p>See the process method for the return value.</p> <h3>spam_report_ifspam</h3>
<p>public instance (\%) spam_report_ifspam (String $msg)</p>
<p>Description: The method implements the report_ifspam call. A report will be returned only if the message is spam.</p>
<p>See the process method for the return value.</p> <h3>check</h3>
<p>public instance (\%) check (String $msg)</p>
<p>Description: The method implements the check call.</p>
<p>See the process method for the return value.</p> <h3>headers</h3>
<p>public instance (\%) headers (String $msg)</p>
<p>Description: This method implements the headers call.</p>
<p>See the process method for the return value.</p> <h3>learn</h3>
<p>public instance (Boolean) learn (String $msg, Integer $learntype)</p>
<p>Description: This method implements the learn call. $learntype should be an integer, 0 for spam, 1 for ham and 2 for forget. The return value is a boolean indicating if the message was learned or not.</p>
<p>An undef return value indicates that there was an error and you should check the resp_code/resp_msg values to determine what the error was.</p> <h3>report</h3>
<p>public instance (Boolean) report (String $msg)</p>
<p>Description: This method provides the report interface to spamd.</p> <h3>revoke</h3>
<p>public instance (Boolean) revoke (String $msg)</p>
<p>Description: This method provides the revoke interface to spamd.</p> <h3>ping</h3>
<p>public instance (Boolean) ping ()</p>
<p>Description: This method performs a server ping and returns 0 or 1 depending on if the server responded correctly.</p> <h2>PRIVATE METHODS</h2> <h3>_create_connection</h3>
<p>private instance (IO::Socket) _create_connection ()</p>
<p>Description: This method sets up a proper IO::Socket connection based on the arguments used when creating the client object.</p>
<p>On failure, it sets an internal error code and returns undef.</p> <h3>_parse_response_line</h3>
<p>private instance (@) _parse_response_line (String $line)</p>
<p>Description: This method parses the initial response line/header from the server and returns its parts.</p>
<p>We have this as a separate method in case we ever decide to get fancy with the response line.</p> <h3>_clear_errors</h3>
<p>private instance () _clear_errors ()</p>
<p>Description: This method clears out any current errors.</p> <h3>_filter</h3>
<p>private instance (\%) _filter (String $msg, String $command)</p>
<p>Description: Makes the actual call to the spamd server for the various filter method (ie PROCESS, CHECK, HEADERS, etc). The command that is passed in is sent to the spamd server.</p>
<p>The return value is a hash reference containing several pieces of information, if available:</p>
<p>content_length</p>
<p>isspam</p>
<p>score</p>
<p>threshold</p>
<p>message (if available)</p>
<p>report (if available)</p>
