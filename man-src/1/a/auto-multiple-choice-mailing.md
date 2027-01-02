---
title: "auto-multiple-choice-mailing(1)"
name: "auto-multiple-choice-mailing"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auto-multiple-choice-mailing/"
description: "auto-multiple-choice-mailing – mail PDF annotated completed answer sheets to students"
---

<p>auto-multiple-choice-mailing – mail PDF annotated completed answer sheets to students</p> <h2>SYNOPSIS</h2>
<pre><code>auto-multiple-choice mailing [--xmlargs args.xml] --project project-dir --students-list students-list.csv [--list-encoding encoding] --email-column col --sender sender-email --subject subject --text email-body [--text-content-type content-type] [--debug file.log] [transport arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The command <b>auto-multiple-choice mailing</b> sends by email the PDF annotated completed answer sheets to the students. Email addresses are taken from the students list file.</p>
<p><b>--project </b><b></b><i>project-dir</i></p>
<p>Gives the project directory.</p>
<p><b>--students-list </b><b></b><i>students-list.csv</i></p>
<p>sets the students list file name.</p>
<p><b>--list-encoding </b><b></b><i>encoding</i></p>
<p>selects an encoding for file <i>students-list.csv</i> (default is utf-8).</p>
<p><b>--email-column </b><b></b><i>col</i></p>
<p>sets the name of the column containing the email addresses of the students in the students list file.</p>
<p><b>--sender </b><b></b><i>sender-email</i></p>
<p>sets the sender email.</p>
<p><b>--cc </b><b></b><i>cc-email-address</i></p>
<p>sets the carbon copy email address.</p>
<p><b>--bcc </b><b></b><i>bcc-email-address</i></p>
<p>sets the blind carbon copy email address.</p>
<p><b>--subject </b><b></b><i>subject</i></p>
<p>sets the subject of the emails to send.</p>
<p><b>--text </b><b></b><i>email-body</i></p>
<p>sets the body text of the emails to send.</p>
<p><b>--text-content-type </b><b></b><i>content-type</i></p>
<p>sets the content-type of email text. <i>content-type</i> may be <b>text/plain</b> or <b>text/html</b>.</p>
<p><b>--attach </b><b></b><i>filename</i></p>
<p>adds file <i>filename</i> as an attachment to all emails sent. Use this option several times to attach multiple files.</p>
<p><b>--transport </b><b></b><i>transport</i></p>
<p>sets the transport to use. <i>transport</i> may be <b>sendmail</b> or <b>SMTP</b>.</p>
<p><b>--debug </b><b></b><i>file.log</i></p>
<p>gives a file to fill with debugging information.</p>
<p><b>--delay </b><b></b><i>time</i></p>
<p>sets a delay of <i>time</i> seconds between each sending.</p> <h2>TRANSPORT ARGUMENTS</h2>
<p>Depending on the value used for argument <i>transport</i>, the following arguments can be added:</p> <h3>Transport sendmail</h3>
<p><b>--sendmail-path </b><b></b><i>path</i></p>
<p>sets the path to the <b>sendmail</b> command (defaults to /usr/sbin/sendmail).</p> <h3>Transport SMTP</h3>
<p><b>--smtp-host </b><b></b><i>host</i></p>
<p>sets the SMTP hostname (defaults to <b>smtp</b>).</p>
<p><b>--smtp-port </b><b></b><i>port</i></p>
<p>sets the port to use (default value is 25).</p>
<p><b>--smtp-ssl </b><b></b><i>mode</i></p>
<p>sets the security mode for the SMTP connection. The option <i>mode</i> can be ssl, starttls, or 0 (unsecured).</p>
<p><b>--smtp-user </b><b></b><i>user</i></p>
<p>sets the username for authenticated SMTP.</p>
<p><b>--smtp-passwd-file </b><b></b><i>file</i></p>
<p>gives the path of a file containing the password (as the first line of the file) for authenticated SMTP.</p> <h2>ARGUMENTS IN A XML FILE</h2>
<p>To avoid encoding problems, one can place some arguments in a XML file and use the <b>--xmlargs </b><b></b><i>file.xml</i> argument as the first command argument. Here is an example of such a file:</p>
 <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;arguments&gt;
  &lt;arg&gt;--sender&lt;/arg&gt;&lt;arg&gt;Bienvenüe &amp;lt;paamc@passoire.fr&amp;gt;&lt;/arg&gt;
  &lt;arg&gt;--text&lt;/arg&gt;&lt;arg&gt;Voilà votre copie corrigée&lt;/arg&gt;
  &lt;arg&gt;--subject&lt;/arg&gt;&lt;arg&gt;QCM&lt;/arg&gt;
&lt;/arguments&gt;</pre> <h2>AUTHORS</h2>
<p><b>Alexis Bienvenüe</b> &lt;paamc@passoire.fr&gt;</p>
<p>Main author</p>
<p><b>Anirvan Sarkar</b></p>
<p>Author and Editor</p>
<p><b>Hiroto Kagotani</b></p>
<p>Editor</p>
<p><b>Frédéric Bréal</b></p>
<p>Author and Editor</p>
<p><b>Jean Bérard</b></p>
<p>Translation from French</p>
<p><b>Georges Khaznadar</b></p>
<p>Translation from French</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2025 Alexis Bienvenüe <br/>
</p>
<p>This document can be used according to the terms of the GNU General Public License, version 2 or later.</p>
