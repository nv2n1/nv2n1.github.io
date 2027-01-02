---
title: "News::Article(3)"
name: "news-article"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-article/"
description: "News::Article – Object for handling Usenet articles in mail or news form."
---

<p>News::Article – Object for handling Usenet articles in mail or news form.</p> <h2>SYNOPSIS</h2>
<pre><code>  use News::Article;</code></pre><p>See below for functions available.</p><h2>DESCRIPTION</h2>
<p>An object for representing a Usenet article (or a mail message). Primarily written for use with mail2news and/or moderation programs. (Not really intended for transit use.)</p> <h2>USAGE</h2>
<pre>  use News::Article;
</pre>
<p>Article exports nothing.</p>
<p>Article objects must be created with the <i>new</i> method.</p> <h3>Article Methods</h3>
<dl> 
<dt>new ()</dt> 
 
<dt>new ( SOURCE [,MAXSIZE [,MAXHEADS]] )</dt> 
<dd>Use this to create a new Article object. Makes an empty article if no parameters are specified, otherwise reads in an article from &quot;SOURCE&quot; as for &quot;read&quot;.</dd> 
<dt>clone ()</dt> 
<dd>Create a new Article as an exact clone of the current one. Returns a ref to the new object.</dd> 
<dt>envelope ( [SENDER] )</dt> 
<dd>If &quot;SENDER&quot; is specified, sets the envelope sender to the specified value (which will then subsequently be used if the article is mailed). Returns the (new or current) envelope sender in any case.</dd> 
<dt>rawheaders ()</dt> 
<dd>Returns a list (or a reference to an array if in scalar context) of the original header lines of the article, as read from the input source. Terminating newlines are not included. (Continued headers are returned as single strings with embedded newlines.)</dd> 
<dt>header_names ()</dt> 
<dd>Returns a list of the names of all headers currently present in the article.</dd> 
<dt>headers ([FIRST [,NEXT [,LAST]]])</dt> 
<dd>Returns a list of all header strings with no terminating newlines. Continued headers will have embedded newlines. <p>FIRST, NEXT and LAST are optional references to arrays of header names. The order of the returned headers is as follows:</p>  <pre> - headers specified by FIRST (one value only per name)
 - headers in the order originally read in (if any)
 - headers specified by NEXT (one value only per name)
 - any remaining headers not named in LAST, sorted by name
 - headers named in LAST (all values)
    </pre> <p>LAST overrides the original order of headers, but NEXT does not. Headers named in LAST will also be grouped together by header name.</p> </dd> 
<dt>headers_first (HDR...)</dt> 
<dd>Set default ordering for <b>headers()</b>.</dd> 
<dt>headers_next (HDR...)</dt> 
<dd>Set default ordering for <b>headers()</b>.</dd> 
<dt>headers_last (HDR...)</dt> 
<dd>Set default ordering for <b>headers()</b>.</dd> 
<dt>set_headers ( NAME, VALUE [, NAME, VALUE [...]] )</dt> 
<dd>For each header name supplied, replace any current occurrences of the header with the specified value(s). Each value may be a single scalar, or a reference to an array of values. Returns undef without completing the assignments if any attempt is made to supply multiple values for a unique header. Undef or empty values cause the header to be deleted. (If an array is supplied, it is not copied. This is probably a mistake and should not be relied on.)</dd> 
<dt>add_headers ( NAME, VALUE [, NAME, VALUE [...]] )</dt> 
<dd>Add new header values without affecting existing ones. Each value is either a single scalar, or a reference to an array of values. Returns undef without completing if any attempt is made to supply duplicate values for a unique header. (If an array reference is supplied, the array is copied.)</dd> 
<dt>drop_headers ( NAME [, NAME [...]] )</dt> 
<dd>Delete all values of the specified header(s).</dd> 
<dt>header ( NAME )</dt> 
<dd>Returns a list of values for the specified header. Returns a null list if the header does not exist. In scalar context, returns the first value found or undef.</dd> 
<dt>rename_header ( SRC, DEST [, ACTION] )</dt> 
<dd>Transform the name of a header without touching the value. Fails if the source header does not exist. Returns undef on failure, true on success. <p>Optional ACTION (may be &quot;drop&quot;, &quot;clobber&quot;, &quot;add&quot;, or &quot;fail&quot; (default)), specifies what to do if both source and destination exist:</p>  <pre>  ACTION     PREVIOUS DEST
  drop       unchanged      (SRC dropped)
  clobber    dropped        (SRC replaces DEST)
  add        preserved      (SRC added to DEST)
  fail       unchanged      (operation fails)
    </pre> </dd> 
<dt>body ()</dt> 
<dd>Return the body of the article as a list of lines (no newlines), or a reference to an array in scalar context (the array may be modified in this case).</dd> 
<dt>lines ()</dt> 
<dd>Returns the number of lines in the article body.</dd> 
<dt>bytes ()</dt> 
<dd>Returns the total size of the article body, not counting newlines.</dd> 
<dt>set_body ( BODY )</dt> 
<dd>Replace the current article body with the specified text. Expects a list, each item of which is either one line, or multiple lines separated by newlines. (Trailing newlines on the values are ignored.)</dd> 
<dt>add_body ( BODY )</dt> 
<dd>Append the specified text to the current article body. Expects a list, each item of which is either one line, or multiple lines separated by newlines, or a reference to an array of lines. (Trailing newlines on the values are ignored.)</dd> 
<dt>trim_blank_lines ()</dt> 
<dd>Remove any trailing blank lines from the article body. Returns the number of lines removed.</dd> 
<dt>read_headers ( SOURCE, MAXSIZE )</dt> 
<dd>Read article headers (terminated by an empty line) from the specified source (see &quot;read&quot; for definition of allowed sources). <p>Gives up (returning undef) if more than MAXSIZE bytes are read. Returns the amount read.</p> </dd> 
<dt>read_body ( SOURCE, MAXSIZE )</dt> 
<dd>Read an article body from the specified source (see &quot;read&quot;). Stops at end of file; fails (returning undef) if MAXSIZE is reached prior to that point. Returns the number of bytes read (may be 0 if the body is null). <p>Trailing blank lines are NOT removed (an incompatible, but regrettably necessary, change from previous versions); see trim_blank_lines if you need to do that.</p> </dd> 
<dt>read ( SOURCE [,MAXSIZE [,MAXHEADS]] )</dt> 
<dd>Reads in an article from &quot;SOURCE&quot;. <p>&quot;SOURCE&quot; may be any of the following:</p> <p>- a CODE ref, which is called to return lines or chunks of data</p> <p>- an ARRAY ref, assumed to contain a list of lines with optional line terminators</p> <p>- a SCALAR ref, assumed to contain text with embedded newlines</p> <p>- a scalar, assumed to be a filename, which is opened and read</p> <p>- anything else is assumed to be a glob, reference to a glob, or reference to a filehandle, and is read from accordingly</p> <p>When reading in articles, &quot;MAXHEADS&quot; is the maximum header size to read (default 8k), and &quot;MAXSIZE&quot; is the maximum article body size (default 256k). If &quot;MAXSIZE&quot; is explicitly specified as 0, then no attempt at reading the body is made. Returns the total number of bytes read, or undef if either limit is reached or no headers were found.</p> </dd> 
<dt>write ( FILE )</dt> 
<dd>Write the entire article to the specified filehandle reference.</dd> 
<dt>write_unique_file ( DIR [,MODE] )</dt> 
<dd>Write the article to a (hopefully) uniquely-named file in the specified directory. The file is written under a temporary name (with a leading period) and relinked when complete. Returns 1 if successful, otherwise undef. <p>MODE is the access mode to use for the created file (default 644); this will be modified in turn by the current umask.</p> <p>The implementation is careful to avoid losing the file or clobbering existing files even in the case of a name collision, but relies on POSIX <b>link()</b> semantics and may fail on lesser operating systems (or buggy NFS implementations).</p> </dd> 
<dt>write_original ( FILE )</dt> 
<dd>Write the original headers followed by the article body to the specified filehandle reference.</dd> 
<dt>sendmail ( [COMMAND] )</dt> 
<dd>Get or set the command and options that will be used to mail the article. Defaults to a system dependent value such as <br/> /usr/sbin/sendmail -oi -oem</dd> 
<dt>mail ( [RECIPIENTS...] )</dt> 
<dd>Mails the article to the specified list of recipients, or to the addressed recipients in the header (To, Cc, Bcc) if none are supplied. Attempts to set the envelope sender to the stored envelope sender, if set, so unset that before mailing if you do not want this behavior.</dd> 
<dt>post ( [CONN] )</dt> 
<dd>Post the article. Avoids inews due to undesirable header munging and unwarranted complaints to stderr. Takes an optional parameter which is a Net::NNTP reference. If supplied, posts the article to it; otherwise opens a new reader connection and posts to that. <p>Throws an exception containing the error message on failure.</p> </dd> 
<dt>ihave ( [CONN] )</dt> 
<dd>Inject the article. Takes an optional parameter which is a Net::NNTP reference. If supplied, posts the article to it; otherwise opens a new transport connection and posts to that. All required headers must already be present, including Path and Message-ID. <p>Throws an exception containing the error message on failure.</p> </dd> 
<dt>add_message_id ( [PREFIX [, DOMAIN] ] )</dt> 
<dd>If the current article lacks a message-id, then create one.</dd> 
<dt>add_date ( [TIME] )</dt> 
<dd>If the current article lacks a date, then add one (in local time). If TIME is specified (numerical Unix time), it is used instead of the current time.</dd> 
<dt>sign_pgpmoose ( GROUP, PASSPHRASE [, KEYID] )</dt> 
<dd>Signs the article according to the PGPMoose spec. We require that pgp be on the path to do this. Takes a &quot;group&quot; which can be either a newsgroup or an address, a PGP password, and an optional key id and returns a null list on success, the PGP error output as a list on failure. <p>If the key id is omitted, we will assume that if the group is an e-mail address, the key id is that address surrounded by &lt;&gt;, and otherwise the key id will be the group with a space on either side. This is so that one can help PGP distinguish between the keys for (say) mod.config and mod.config.status. The PGP key id should be something like:</p>  <pre>  Moderator of group.name &lt;request-address@some.host&gt;
    </pre> <p>The article to be signed must already have all of the headers needed by PGPMoose (Newsgroups, From, Subject) or this will fail. Message-ID is added if necessary.</p> </dd> 
<dt>verify_pgpmoose ( GROUP )</dt> 
<dd>Verifies an article signature according to the PGPMoose spec. We require that pgp be on the path to do this. Takes a &quot;group&quot; which can be either a newsgroup or an address, and an optional key id. <p>Looks for a X-Auth header matching the specified group or address, and if found, checks the validity of the signature. If successful, returns the signer identity (from the PGP output), otherwise returns false.</p> </dd> 
<dt>sign_control ( KEYID, PASSPHRASE [, HEADER [...] ] )</dt> 
<dd>Signs the article in the manner used for control messages. This is derived from signcontrol, written by David Lawrence, but with fewer sanity checks since we assume people know what they're doing. Caveat programmer. <p>We take a key id, a PGP password, and an optional list of extra headers to add to the signature. By default, Subject, Control, Message-ID, Date, From, and Sender are signed. Any signed header that isn't present in the article will be signed with an empty value. Date and Message-ID are automatically added if needed.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>This module is not fully transparent. In particular:</p>
<ul> <li>Case of headers is smashed</li> <li>improper duplicate headers may be discarded</li> <li>Broken or dubious header names are not preserved</li>
</ul>
<p>These factors make it undesirable to use this module in news transit applications.</p> <h2>AUTHOR</h2>
<p>Written by Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p>
<p>Thanks to Russ Allbery &lt;rra@stanford.edu&gt; for comments and suggestions.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997-2002 Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p>
<p>This code may be used and/or distributed under the same terms as Perl itself.</p>
