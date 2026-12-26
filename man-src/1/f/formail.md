---

title: "formail(1)"
name: "formail"
section: "1"
letter: "f"
url: "/docs/linux/man/1-formail/"
description: "formail – mail (re)formatter"
---

<p>formail – mail (re)formatter</p> <h2>SYNOPSIS</h2>
<pre><code>formail [+skip] [-total]
    [-bczfrktedqBY] [-p prefix] [-D maxlen
    idcache] [-l folder] [-x headerfield]
    [-X headerfield] [-a headerfield] [-A
    headerfield] [-i headerfield] [-I
    headerfield] [-u headerfield] [-U
    headerfield] [-R oldfield newfield] [-n
    [maxprocs ]] [-m minfields] [-s [command
    [arg ...]]]
  
  formail -v</code></pre><h2>DESCRIPTION</h2>
<p><b>formail</b> is a filter that can be used to force mail into mailbox format, perform `From ' escaping, generate auto-replying headers, do simple header munging/extracting or split up a mailbox/digest/articles file. The mail/mailbox/article contents will be expected on stdin.</p>
<p>If formail is supposed to determine the sender of the mail, but is unable to find any, it will substitute `foo@bar'.</p>
<p>If formail is started without any command line options, it will force any mail coming from stdin into mailbox format and will escape <b>all</b> bogus `From ' lines with a `&gt;'. <br/>
</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Formail will print its version number and exit.</dd> 
<dt><b>-b</b></dt> 
<dd>Don't escape any bogus mailbox headers (i.e., lines starting with `From ').</dd> 
<dt><i><b>-p</b> prefix</i></dt> 
<dd>Define a different quotation prefix. If unspecified it defaults to `&gt;'.</dd> 
<dt><b>-Y</b></dt> 
<dd>Assume traditional Berkeley mailbox format, ignoring any <b>Content-Length:</b> fields.</dd> 
<dt><b>-c</b></dt> 
<dd>Concatenate continued fields in the header. Might be convenient when postprocessing mail with standard (line oriented) text utilities.</dd> 
<dt><b>-z</b></dt> 
<dd>Ensure a whitespace exists between field name and content. Zap fields which contain only a single whitespace character. Zap leading and trailing whitespace on fields extracted with <b>-x</b>.</dd> 
<dt><b>-f</b></dt> 
<dd>Force formail to simply pass along any non-mailbox format (i.e., don't generate a `From ' line as the first line).</dd> 
<dt><b>-r</b></dt> 
<dd>Generate an auto-reply header. This will normally throw away all the existing fields (except X-Loop:) in the original message, fields you wish to preserve need to be named using the <b>-i</b> option. If you use this option in conjunction with <b>-k</b>, you can prevent the body from being `escaped' by also specifying <b>-b</b>.</dd> 
<dt><b>-k</b></dt> 
<dd>When generating the auto-reply header or when extracting fields, keep the body as well.</dd> 
<dt><b>-t</b></dt> 
<dd>Trust the sender to have used a valid return address in his header. This causes formail to select the <i>header sender</i> instead of the <i>envelope sender</i> for the reply. This option should be used when generating auto-reply headers from news articles or when the sender of the message is expecting a reply.</dd> 
<dt><b>-s</b></dt> 
<dd>The input will be split up into separate mail messages, and piped into a program one by one (a new program is started for every part). <b>-s</b> has to be the last option specified, the first argument following it is expected to be the name of a program, any other arguments will be passed along to it. If you omit the program, then formail will simply concatenate the split mails on stdout again. See <b>FILENO</b>.</dd> 
<dt><i><b>-n</b> [maxprocs]</i></dt> 
<dd>Tell formail not to wait for every program to finish before starting the next (causes splits to be processed in parallel). <i>Maxprocs</i> optionally specifies an upper limit on the number of concurrently running processes.</dd> 
<dt><b>-e</b></dt> 
<dd>Do not require empty lines to be preceding the header of a new message (i.e., the messages could start on every line).</dd> 
<dt><b>-d</b></dt> 
<dd>Tell formail that the messages it is supposed to split need not be in strict mailbox format (i.e., allows you to split digests/articles or non-standard mailbox formats). This disables recognition of the <b>Content-Length:</b> field.</dd> 
<dt><b>-l folder</b></dt> 
<dd>Generate a log summary in the same style as procmail. This includes the entire &quot;From &quot; line, the Subject: header field, the folder, and the size of the message in bytes. The mailstat command can be used to summarize logs in this format.</dd> 
<dt><b>-B</b></dt> 
<dd>Makes formail assume that it is splitting up a BABYL rmail file.</dd> 
<dt><i><b>-m</b> minfields</i></dt> 
<dd>Allows you to specify the number of consecutive headerfields formail needs to find before it decides it found the start of a new message, it defaults to 2.</dd> 
<dt><b>-q</b></dt> 
<dd>Tells formail to (still detect but) be quiet about write errors, duplicate messages and mismatched <b>Content-Length:</b> fields. This option is on by default, to make it display the messages use <b>-q-</b>.</dd> 
<dt><i><b>-D</b> maxlen idcache</i></dt> 
<dd>Formail will detect if the Message-ID of the current message has already been seen using an <i>idcache</i> file of approximately <i>maxlen</i> size. If not splitting, it will return success if a duplicate has been found. If splitting, it will not output duplicate messages. If used in conjunction with <b>-r</b>, formail will look at the <i>mail address</i> of the envelope sender <i>instead</i> at the Message-ID.</dd> 
<dt><i><b>-x</b> headerfield</i></dt> 
<dd>Extract the contents of this <i>headerfield</i> from the header. Line continuations will be left intact; if you want the value on a single line then you'll also need the <b>-c</b> option.</dd> 
<dt><i><b>-X</b> headerfield</i></dt> 
<dd>Same as <b>-x</b>, but also preserves/includes the field name.</dd> 
<dt><i><b>-a</b> headerfield</i></dt> 
<dd>Append a custom <i>headerfield</i> onto the header; but only if a similar field does not exist yet. If you specify either one of the field names <b>Message-ID:</b> or <b>Resent-Message-ID:</b> with no field contents, then formail will generate a unique message-ID for you.</dd> 
<dt><i><b>-A</b> headerfield</i></dt> 
<dd>Append a custom <i>headerfield</i> onto the header in any case.</dd> 
<dt><i><b>-i</b> headerfield</i></dt> 
<dd>Same as <b>-A</b>, except that any existing similar fields are renamed by prepending an ``Old-'' prefix. If <i>headerfield</i> consists only of a field-name, it will not be appended.</dd> 
<dt><i><b>-I</b> headerfield</i></dt> 
<dd>Same as <b>-i</b>, except that any existing similar fields are simply removed. If <i>headerfield</i> consists only of a field-name, it effectively deletes the field.</dd> 
<dt><i><b>-u</b> headerfield</i></dt> 
<dd>Make the first occurrence of this field unique, and thus delete all subsequent occurrences of it.</dd> 
<dt><i><b>-U</b> headerfield</i></dt> 
<dd>Make the last occurrence of this field unique, and thus delete all preceding occurrences of it.</dd> 
<dt><i><b>-R</b> oldfield newfield</i></dt> 
<dd>Renames all occurrences of the fieldname <i>oldfield</i> into <i>newfield</i>.</dd> 
<dt><i><b>+</b>skip</i></dt> 
<dd>Skip the first <i>skip</i> messages while splitting.</dd> 
<dt><i><b>-</b>total</i></dt> 
<dd>Output at most <i>total</i> messages while splitting.</dd>
</dl> <h2>NOTES</h2>
<p>When renaming, removing, or extracting fields, partial fieldnames may be used to specify all fields that start with the specified value.</p>
<p>By default, when generating an auto-reply header formail selects the envelope sender from the input message. This is correct for vacation messages and other automatic replies regarding the routing or delivery of the original message. If the sender is expecting a reply or the reply is being generated in response to the contents of the original message then the -t option should be used.</p>
<p><b>RFC822</b>, the original standard governing the format of Internet mail messages, did not specify whether Resent header fields (those that begin with `Resent-', such as `Resent-From:') should be considered when generating a reply. Since then, the recommended usage of the Resent headers has evolved to consider them as purely informational and not for use when generating a reply. This has been codified in <b>RFC2822</b>, the new Internet Message Format standard, which states in part:</p>
<dl> 
 
<dd>Resent fields are used to identify a message as having been reintroduced into the transport system by a user. The purpose of using resent fields is to have the message appear to the final recipient as if it were sent directly by the original sender, with all of the original fields remaining the same....They MUST NOT be used in the normal processing of replies or other such automatic actions on messages.</dd>
</dl>
<p>While formail now ignores Resent headers when generating header replies, versions of formail prior to 3.14 gave such headers a high precedence. If the old behavior is needed for established applications it can be specified by calling formail with the option `-a Resent-' in addition to the -r and -t options. This usage is deprecated and should not be used in new applications. <br/>
</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FILENO</b></dt> 
<dd>While splitting, formail assigns the message number currently being output to this variable. By presetting FILENO, you can change the initial message number being used and the width of the zero-padded output. If FILENO is unset it will default to 000. If FILENO is non-empty and does not contain a number, FILENO generation is disabled.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To split up a digest one usually uses:</p> <pre>formail +1 -ds &gt;&gt;the_mailbox_of_your_choice</pre> 
<p>or</p> <pre>formail +1 -ds procmail</pre> 
<p>To remove all Received: fields from the header:</p> <pre>formail -I Received:</pre> 
<p>To remove all fields except From: and Subject: from the header:</p> <pre>formail -k -X From: -X Subject:</pre> 
<p>To supersede the Reply-To: field in a header you could use:</p> <pre>formail -i &quot;Reply-To: foo@bar&quot;</pre> 
<p>To convert a non-standard mailbox file into a standard mailbox file you can use:</p> <pre>formail -ds &lt;old_mailbox &gt;&gt;new_mailbox</pre> 
<p>Or, if you have a very tolerant mailer:</p> <pre>formail -a Date: -ds &lt;old_mailbox &gt;&gt;new_mailbox</pre> 
<p>To extract the header from a message:</p> <pre>formail -X &quot;&quot;</pre> 
<p>or</p> <pre>sed -e '/^$/ q'</pre> 
<p>To extract the body from a message:</p> <pre>formail -I &quot;&quot;</pre> 
<p>or</p> <pre>sed -e '1,/^$/ d'</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mail/">mail</a></b>(1), <b>sendmail</b>(8), <b><a href="/docs/linux/man/1-procmail/">procmail</a></b>(1), <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b>RFC822</b>, <b>RFC2822</b>, <b>RFC1123</b></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Can't fork</dt> 
<dd>Too many processes on this machine.</dd> 
<dt>Content-Length: field exceeds actual length by nnn bytes</dt> 
<dd>The Content-Length: field in the header specified a length that was longer than the actual body. This causes this message to absorb a number of subsequent messages following it in the same mailbox.</dd> 
<dt>Couldn't write to stdout</dt> 
<dd>The program that formail was trying to pipe into didn't accept all the data formail sent to it; this diagnostic can be suppressed by the <b>-q</b> option.</dd> 
<dt>Duplicate key found: x</dt> 
<dd>The Message-ID or sender x in this message was found in the idcache; this diagnostic can be suppressed by the <b>-q</b> option.</dd> 
<dt>Failed to execute &quot;x&quot;</dt> 
<dd>Program not in path, or not executable.</dd> 
<dt>File table full</dt> 
<dd>Too many open files on this machine.</dd> 
<dt>Invalid field-name: &quot;x&quot;</dt> 
<dd>The specified field-name &quot;x&quot; contains control characters, or cannot be a partial field-name for this option.</dd>
</dl> <h2>WARNINGS</h2>
<p>You can save yourself and others a lot of grief if you try to avoid using this autoreply feature on mails coming through mailinglists. Depending on the format of the incoming mail (which in turn depends on both the original sender's mail agent and the mailinglist setup) formail could decide to generate an autoreply header that replies to the list.</p>
<p>In the tradition of UN*X utilities, formail will do exactly what you ask it to, even if it results in a non-<b>RFC822</b> compliant message. In particular, formail will let you generate header fields whose name ends in a space instead of a colon. While this is correct for the leading `From ' line, that line is not a header field so much as the message separator for the mbox mailbox format. Multiple occurrences of such a line or any other colonless header field will be considered by many mail programs, including formail itself, as the beginning of a new message. Others will consider the message to be corrupt. Because of this, you should not use the <b>-i</b> option with the `From ' line as the resulting renamed line, `Old-From ', will probably not do what you want it to. If you want to save the original `From ' line, rename it with the <b>-R</b> option to a legal header field such as `X-From_:'. <br/>
</p> <h2>BUGS</h2>
<p>When formail has to generate a leading `From ' line it normally will contain the current date. If formail is given the option `-a Date:', it will use the date from the `Date:' field in the header (if present). However, since formail copies it verbatim, the format will differ from that expected by most mail readers.</p>
<p>If formail is instructed to delete or rename the leading `From ' line, it will not automatically regenerate it as usual. To force formail to regenerate it in this case, include <b>-a 'From '</b>.</p>
<p>If formail is not called as the first program in a pipe and it is told to split up the input in several messages, then formail will not terminate until the program it receives the input from closes its output or terminates itself.</p>
<p>If formail is instructed to generate an autoreply mail, it will <b>never</b> put more than one address in the `To:' field. <br/>
</p> <h2>MISCELLANEOUS</h2>
<p>Formail is eight-bit clean.</p>
<p>When formail has to determine the sender's address, every <b>RFC822</b> conforming mail address is allowed. Formail will always strip down the address to its minimal form (deleting excessive comments and whitespace).</p>
<p>The regular expression that is used to find `real' postmarks is:</p> <pre>&quot;\n\nFrom [\t ]*[^\t\n ]+[\t ]+[^\n\t ]&quot;</pre> 
<p>If a <b>Content-Length:</b> field is found in a header, formail will copy the number of specified bytes in the body verbatim before resuming the regular scanning for message boundaries (except when splitting digests or Berkeley mailbox format is assumed).</p>
<p>Any header lines immediately following the leading `From ' line that start with `&gt;From ' are considered to be a continuation of the `From ' line. If instructed to rename the `From ' line, formail will change each leading `&gt;' into a space, thereby transforming those lines into normal <b>RFC822</b> continuations. <br/>
</p> <h2>NOTES</h2>
<p>Calling up formail with the -h or -? options will cause it to display a command-line help page.</p> <h2>SOURCE</h2>
<p>This program is part of the <i>procmail mail-processing-package</i> (v3.24) available at http://www.procmail.org/ or ftp.procmail.org in <b>pub/procmail/</b>.</p> <h2>MAILINGLIST</h2>
<p>There exists a mailinglist for questions relating to any program in the procmail package:</p> <pre>&lt;procmail-users@procmail.org&gt;
</pre> <pre>for submitting questions/answers.</pre> <p>&lt;procmail-users-request@procmail.org&gt;</p>
<pre>for subscription requests.</pre>  <p> <br/> If you would like to stay informed about new versions and official patches send a subscription request to</p> <pre>procmail-announce-request@procmail.org</pre> <p>(this is a readonly list).</p><h2>AUTHORS</h2>
<p>Stephen R. van den Berg</p> <pre>&lt;srb@cuci.nl&gt;</pre>
