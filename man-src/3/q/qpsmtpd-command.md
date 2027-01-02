---
title: "Qpsmtpd::Command(3)"
name: "qpsmtpd-command"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-command/"
description: "Qpsmtpd::Command – parse arguments to SMTP commands"
---

<p>Qpsmtpd::Command – parse arguments to SMTP commands</p> <h2>DESCRIPTION</h2>
<p><b>Qpsmtpd::Command</b> provides just one public sub routine: <b>parse()</b>.</p>
<p>This sub expects two or three arguments. The first is the name of the SMTP command (such as <i>HELO</i>, <i>MAIL</i>, ...). The second must be the remaining of the line the client sent.</p>
<p>If no third argument is given (or it's not a reference to a CODE) it parses the line according to RFC 1869 (SMTP Service Extensions) for the <i>MAIL</i> and <i>RCPT</i> commands and splitting by spaces (&quot; &quot;) for all other.</p>
<p>Any module can supply it's own parsing routine by returning a sub routine reference from a hook_*_parse. This sub will be called with <i>$self</i><i></i>, <i></i><i>$cmd</i><i></i> and <i></i><i>$line</i><i></i>.</p>
<p>On successfull parsing it MUST return <b>OK</b> (the constant from <i>Qpsmtpd::Constants</i>) success as first argument and a list of values, which will be the arguments to the hook for this command.</p>
<p>If parsing failed, the second returned value (if any) will be returned to the client as error message.</p> <h2>EXAMPLE</h2>
<p>Inside a plugin</p>

<pre> sub hook_unrecognized_command_parse {
    my ($self, $transaction, $cmd) = @_;
    return (OK, \&amp;bdat_parser) if ($cmd eq 'bdat');
 }
 sub bdat_parser {
    my ($self,$cmd,$line) = @_;
    # .. do something with $line...
    return (DENY, &quot;Invalid arguments&quot;) 
      if $some_reason_why_there_is_a_syntax_error;
    return (OK, @args);
 }
 sub hook_unrecognized_command {
    my ($self, $transaction, $cmd, @args) = @_;
    return (DECLINED) if ($self-&gt;qp-&gt;connection-&gt;hello eq 'helo');
    return (DECLINED) unless ($cmd eq 'bdat');
    ....
 }
</pre>
