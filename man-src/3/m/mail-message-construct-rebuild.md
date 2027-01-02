---
title: "Mail::Message::Construct::Rebuild(3)"
name: "mail-message-construct-rebuild"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-construct-rebuild/"
description: "Mail::Message::Construct::Rebuild – modify a Mail::Message"
---

<p>Mail::Message::Construct::Rebuild – modify a Mail::Message</p> <h2>SYNOPSIS</h2>
<pre><code>  my $cleanup = $msg-&gt;rebuild;</code></pre><h2>DESCRIPTION</h2>
<p>Modifying existing messages is a pain, certainly if this has to be done in an automated fashion. The problems are especially had when multiparts have to be created or removed. The <b>rebuild()</b> method tries to simplify this task and add some standard features.</p> <h2>METHODS</h2> <h3>Constructing a message</h3>
<dl> 
<dt>$obj-&gt;<b>rebuild</b>(%options)</dt> 
<dd>Reconstruct an existing message into something new. Returned is a new message when there were modifications made, &quot;undef&quot; if the message has no body left, or the original message when no modifications had to be made. <p>Examples of use: you have a message which only contains html, and you want to translate it into a multipart which contains the original html and the textual translation of it. Or, you have a message with parts flagged to be deleted, and you want those changes be incorparted in the memory structure. Another possibility: clear all the resent groups (see Mail::Message::Head::ResentGroup) from the header, before it is written to file.</p> <p>Reconstructing is a hazardous task, where multi level multiparts and nested messages come into play. The rebuild method tries to simplify handing these messages for you.</p>  <pre> -Option         --Default
  extra_rules      []
  keep_message_id  false
  rules            &lt;see text&gt;
    </pre> </dd>
</dl> <dl> 
<dt>extra_rules =&gt; ARRAY</dt> 
<dd>The standard set of rules, which is the default for the &quot;rules&quot; option, is a moderest setting. In stead of copying that list into a full set of rules of your own, you can also specify only some additional rules which will be prependend to the default rule set. <p>The order of the rules is respected, which means that you do not always need to rewrite the whole rule is (see &quot;rule&quot; option). For instance, the extra rule of &quot;removeDeletedParts&quot; returns an &quot;undef&quot;, which means that it cancels the effect of the default rule &quot;replaceDeletedParts&quot;.</p> </dd> 
<dt>keep_message_id =&gt; BOOLEAN</dt> 
<dd>The message-id is an unique identification of the message: no two messages with different content shall exist anywhere. However in practice, when a message is changed during transmission, the id is often incorrectly not changed. This may lead to complications in application which see both messages with the same id.</dd> 
<dt>rules =&gt; ARRAY</dt> 
<dd>The ARRAY is a list of rules, which each describe an action which will be called on each part which is found in the message. Most rules probably won't match, but some will bring changes to the content. Rules can be specified as method name, or as code reference. See the &quot;DETAILS&quot; chapter in this manual page, and <b>recursiveRebuildPart()</b>. <p>By default, only the relatively safe transformations are performed: &quot;replaceDeletedParts&quot;, &quot;descendMultiparts&quot;, &quot;descendNested&quot;, &quot;flattenMultiparts&quot;, &quot;flattenEmptyMultiparts&quot;. In the future, more safe transformations may be added to this list.</p> </dd>
</dl> <p>» example:</p>

<pre>  # remove all deleted parts
  my $cleaned = $msg-&gt;rebuild(keep_message_id =&gt; 1);
  $folder-&gt;addMessage($cleaned) if defined $cleaned;
  # Replace deleted parts by a place-holder
  my $cleaned = $msg-&gt;rebuild(
    keep_message_id =&gt; 1,
    extra_rules =&gt; [ 'removeEmpty', 'flattenMultiparts' ],
  );
</pre> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>recursiveRebuildPart</b>($part, %options)</dt> 
<dd>   <pre> -Option--Default
  rules   &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>rules =&gt; \@rules</dt> 
<dd>Rules are method names which can be called on messages and message parts objects. The ARRAY can also list code references which can be called. In any case, each rule will be called the same way:  <pre>  $code-&gt;(MESSAGE, PART)
    </pre> <p>The return can be &quot;undef&quot; or any complex construct based on a Mail::Message::Part or coerceable into such a part. For each part, all rules are called in sequence. When a rule returns a changed object, the rules will start all over again, however &quot;undef&quot; will immediately stop it.</p> </dd>
</dl>  <h2>DETAILS</h2> <h3>Rebuilding a message</h3>
<p>Modifying an existing message is a complicated job. Not only do you need to know what you are willing to change, but you have to take care about multiparts (possibly nested in multiple levels), rfc822 encapsulated messages, header field consistency, and so on. The <b>rebuild()</b> method let you focus on the task, and takes care of the rest.</p>
<p>The <b>rebuild()</b> method uses rules to transform the one message into an other. If one or more of the rules apply, a new message will be returned. A simple numeric comparison tells whether the message has changed. For example</p>

<pre>  print &quot;No change&quot;
     if $message == $message-&gt;rebuild;
</pre>
<p>Transformation is made with a set of rules. Each rule performs only a small step, which makes is easily configurable. The rules are ordered, and when one makes a change to the result, the result will be passed to all the rules again until no rule makes a change on the part anymore. A rule may also return &quot;undef&quot; in which case the part will be removed from the (resulting) message.</p>
<p><i>General rules</i></p>
<p>This sections describes the general configuration rules: all quite straight forward transformations on the message structure. The rules marked with (*) are used by default.</p>
<ul> <li>descendMultiparts (*) <p>Apply the rules to the parts of (possibly nested) multiparts, not only to the top-level message.</p> </li> <li>descendNested (*) <p>Apply the rules to the &quot;message/rfc822&quot; encapsulated message as well.</p> </li> <li>flattenEmptyMultiparts (*) <p>Multipart messages which do not have any parts left are replaced by a single part which contains the preamble, epilogue and a brief explanation.</p> </li> <li>flattenMultiparts (*) <p>When a multipart contains only one part, that part will take the place of the multipart: the removal of a level of nesting. This way, the preamble and epilogue of the multipart (which do not have a meaning, officially) are lost.</p> </li> <li>flattenNesting <p>Remove the &quot;message/rfc822&quot; encapsulation. Only the content related lines of the encapsulated body are preserved one level higher. Other information will be lost, which is often not too bad.</p> </li> <li>removeDeletedParts <p>All parts which are flagged for deletion are removed from the message without leaving a trace. If a nested message is encountered which has its encapsulated content flagged for deletion, it will be removed as a whole.</p> </li> <li>removeEmptyMultiparts <p>Multipart messages which do not have any parts left are removed. The information in preamble and epiloge is lost.</p> </li> <li>removeEmptyBodies <p>Simple message bodies which do not contain any lines of content are removed. This will loose the information which is stored in the headers of these bodies.</p> </li> <li>replaceDeletedParts (*) <p>All parts of the message which are flagged for deletion are replace by a message which says that the part is deleted.</p> </li>
</ul>
<p>You can specify a selection of these rules with rebuild(rules) and rebuild(extra_rules).</p>
<p><i>Conversion rules</i></p>
<p>This section describes the rules which try to be smart with the content. Please contribute with ideas and implementations.</p>
<ul> <li>removeHtmlAlternativeToText <p>When a multipart alternative is encountered, which contains both a plain text and an html part, then the html part is deleted. Especially useful in combination with the &quot;flattenMultiparts&quot; rule.</p> </li> <li>textAlternativeForHtml <p>Any &quot;text/html&quot; part which is not accompanied by an alternative plain text part will have one added. You must have a working Mail::Message::Convert::HtmlFormatText, which means that HTML::TreeBuilder and HTML::FormatText must be installed on your system.</p> <p>When you are planning to create an automatic html to plain text filter for your email, then have a look at &lt;https://github.com/logological/mimestrip&gt;</p> </li>
</ul>
<p>» Example: using parameter with &quot;textAlternativeForHtml&quot;</p>

<pre>  my $result = $msg-&gt;rebuild(
    extra_rules =&gt; [ 'textAlternativeForHtml' ],
    textAlternativeForHtml =&gt; { leftmargin =&gt; 0 },
  );
</pre>
<dl> 
<dt>•</dt> 
<dd>removeExtraAlternativeText <p>[2.110] When a multipart alternative is encountered, deletes all its parts except for the last part (the preferred part in accordance with RFC2046). In practice, this normally results in the alternative plain text part being deleted of an html message. Useful in combination with the &quot;flattenMultiparts&quot; rule.</p> </dd>
</dl>
<p><i>Adding your own rules</i></p>
<p>If you have designed your own rule, please consider contributing this to Mail::Box; it may be useful for other people as well.</p>
<p>Each rule is called</p>

<pre>  my $new = $code-&gt;($message, $part, %options)
</pre>
<p>where the %options are defined by the rebuild() method internals. At least the &quot;rules&quot; option is passed, which is a full expansion of all the rules which will be applied.</p>
<p>Your subroutine shall return $part if no changes are needed, &quot;undef&quot; if the part should be removed, and any newly constructed &quot;Mail::Message::Part&quot; when a change is required. It is easiest to start looking at the source code of this package, and copy from a comparible routine.</p>
<p>When you have your own routine, you simply call:</p>

<pre>  my $rebuild_message = $message-&gt;rebuild(
    extra_rules =&gt; [ \&amp;my_own_rule, 'other_rule' ],
  );
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: no rebuild rule $name defined.</dt> 
<dd>Cast by rebuild()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 244:</dt> 
<dd>You forgot a '=back' before '=head4'</dd> 
<dt>Around line 251:</dt> 
<dd>'=item' outside of any '=over'</dd>
</dl>
