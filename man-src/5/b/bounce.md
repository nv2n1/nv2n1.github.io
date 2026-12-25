---
title: "bounce(5)"
name: "bounce"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bounce/"
description: "bounce – Postfix bounce message template format"
---

<p>bounce – Postfix bounce message template format</p> <h2>SYNOPSIS</h2>
<pre><code>bounce_template_file = /etc/postfix/bounce.cf
postconf -b [template_file]</code></pre><h2>DESCRIPTION</h2><p>The Postfix <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) server produces delivery status notification (DSN) messages for undeliverable mail, delayed mail, successful delivery or address verification requests.</p>
<p>By default, these notifications are generated from built-in templates with message headers and message text. Sites can override the built-in information by specifying a bounce template file with the <b>bounce_template_file</b> configuration parameter.</p>
<p>This document describes the general procedure to create a bounce template file, followed by the specific details of bounce template formats.</p> <h2>GENERAL PROCEDURE</h2>
<pre></pre>
<p>To create a customized bounce template file, create a temporary copy of the file <b>/etc/postfix/bounce.cf.default</b> and edit the temporary file.</p>
<p>To preview the results of $<i>name</i> expansions in the template text, use the command</p>

<pre>    <b>postconf -b</b> <i>temporary_file</i></pre>
<p>Errors in the template will be reported to the standard error stream and to the syslog daemon.</p>
<p>While previewing the text, be sure to pay particular attention to the expansion of time value parameters that appear in the delayed mail notification text.</p>
<p>Once the result is satisfactory, copy the template to the Postfix configuration directory and specify in main.cf something like:</p>

<pre>/etc/postfix/main.cf:
    bounce_template_file = /etc/postfix/bounce.cf</pre> <h2>TEMPLATE FILE FORMAT</h2>
<pre></pre>
<p>The template file can specify templates for failed mail, delayed mail, successful delivery or for address verification. These templates are named <b>failure_template</b>, <b>delay_template</b>, <b>success_template</b> and <b>verify_template</b>, respectively. You can but do not have to specify all four templates in a bounce template file.</p>
<p>Each template starts with &quot;<i>template_name</i><b> = &lt;&lt;EOF</b>&quot; and ends with a line that contains the word &quot;<b>EOF</b>&quot; only. You can change the word EOF, but you can't enclose it in quotes as with the shell or with Perl (<i>template_name</i><b></b> <b>= &lt;&lt;'EOF'</b>). Here is an example:</p>

<pre>    # The failure template is used for undeliverable mail.
    failure_template = &lt;&lt;EOF
    Charset: us-ascii
    From: MAILER-DAEMON (Mail Delivery System)
    Subject: Undelivered Mail Returned to Sender
    Postmaster-Subject: Postmaster Copy: Undelivered Mail
    This is the mail system at host $myhostname.
    I'm sorry to have to inform you that your message could not
    be delivered to one or more recipients. It's attached below.
    For further assistance, please send mail to postmaster.
    If you do so, please include this problem report. You can
    delete your own text from the attached returned message.
                       The mail system
    EOF</pre>
<p>The usage and specification of bounce templates is subject to the following restrictions:</p>
<ul> <li>No special meaning is given to the backslash character or to leading whitespace; these are always taken literally.</li> <li>Inside the &lt;&lt; context, the &quot;$&quot; character is special. To produce a &quot;$&quot; character as output, specify &quot;$$&quot;.</li> <li>Outside the &lt;&lt; context, lines beginning with &quot;#&quot; are ignored, as are empty lines, and lines consisting of whitespace only.</li>
</ul>
<p>Examples of all templates can be found in the file <b>bounce.cf.default</b> in the Postfix configuration directory.</p> <h2>TEMPLATE HEADER FORMAT</h2>
<pre></pre>
<p>The first portion of a bounce template consists of optional template headers. Some become message headers in the delivery status notification; some control the formatting of that notification. Headers not specified in a template will be left at their default value.</p>
<p>The following headers are supported:</p>
<dl> 
<dt><b>Charset:</b></dt> 
<dd>The MIME character set of the template message text. See the &quot;TEMPLATE MESSAGE TEXT FORMAT&quot; description below.</dd> 
<dt><b>From:</b></dt> 
<dd>The sender address in the message header of the delivery status notification.</dd> 
<dt><b>Subject:</b></dt> 
<dd>The subject in the message header of the delivery status notification that is returned to the sender.</dd> 
<dt><b>Postmaster-Subject:</b></dt> 
<dd>The subject that will be used in Postmaster copies of undeliverable or delayed mail notifications. These copies are sent under control of the notify_classes configuration parameter.</dd>
</dl>
<p>The usage and specification of template message headers is subject to the following restrictions:</p>
<ul> <li>Template message header names can be specified in upper case, lower case or mixed case. Postfix always produces bounce message header labels of the form &quot;<b>From:</b>&quot; and &quot;<b>Subject:</b>&quot;.</li> <li>Template message headers must not span multiple lines.</li> <li>Template message headers do not support $parameter expansions.</li> <li>Template message headers must contain ASCII characters only, and must not contain ASCII null characters.</li>
</ul> <h2>TEMPLATE MESSAGE TEXT FORMAT</h2>
<pre></pre>
<p>The second portion of a bounce template consists of message text. As the above example shows, template message text may contain main.cf $parameters. Besides the parameters that are defined in main.cf, the following parameters are treated specially depending on the suffix that is appended to their name.</p>
<dl> 
<dt><b>delay_warning_time_</b><i>suffix</i></dt> 
<dd>Expands into the value of the <b>delay_warning_time</b> parameter, expressed in the time unit specified by <i>suffix</i>, which is one of <b>seconds</b>, <b>minutes</b>, <b>hours</b><b>, </b><b>days</b>, or <b>weeks</b>.</dd> 
<dt><b>maximal_queue_lifetime_</b><i>suffix</i></dt> 
<dd>Expands into the value of the <b>maximal_queue_lifetime</b> parameter, expressed in the time unit specified by <i>suffix</i>. See above under <b>delay_warning_time</b> for possible <i>suffix</i> values.</dd> 
<dt><b>mydomain</b></dt> 
<dd>Expands into the value of the <b>mydomain</b> parameter. With &quot;smtputf8_enable = yes&quot;, this replaces ACE labels (xn--mumble) with their UTF-8 equivalent. <p>This feature is available in Postfix 3.0.</p> </dd> 
<dt><b>myhostname</b></dt> 
<dd>Expands into the value of the <b>myhostname</b> parameter. With &quot;smtputf8_enable = yes&quot;, this replaces ACE labels (xn--mumble) with their UTF-8 equivalent. <p>This feature is available in Postfix 3.0.</p> </dd>
</dl>
<p>The usage and specification of template message text is subject to the following restrictions:</p>
<ul> <li>The template message text is not sent in Postmaster copies of delivery status notifications.</li> <li>If the template message text contains non-ASCII characters, Postfix requires that the <b>Charset:</b> template header is updated. Specify an appropriate superset of US-ASCII. A superset is needed because Postfix appends ASCII text after the message template when it sends a delivery status notification.</li>
</ul> <h2>SEE ALSO</h2>
<pre>bounce(8), Postfix delivery status notifications
postconf(5), configuration parameters</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The Postfix bounce template format was originally developed by Nicolas Riendeau.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
