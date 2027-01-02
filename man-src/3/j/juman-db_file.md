---
title: "Juman::DB_File(3)"
name: "juman-db_file"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-db_file/"
description: "Juman::DB_File – Wrapper class of DB_File"
---

<p>Juman::DB_File – Wrapper class of DB_File</p> <h2>SYNOPSIS</h2>
<pre><code> use Juman::DB_File;
 use encoding "euc-jp";
 tie( %hash, 'Juman::DB_File', $dbfile, &amp;O_CREAT ) or die;
 $hash{"æ·»å—"} = "å€¤";
 while( my( $key, $value ) = each %hash ){
     print "$key:$value\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>Perl-5.8.x ã�¯å†…éƒ¨æ–‡å—ã‚³ãƒ¼ãƒ‰ã�¨ã�—ã�¦ Unicode ã‚’æŽ¡ç”¨ã�—ã�¦ã�„ã‚‹ï¼Žã��ã�®ã�Ÿã‚�ï¼Œæ—¥ æœ¬èªž EUC ã�§è¨˜è¿°ã�•ã‚Œã�Ÿãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’å�‚ç…§ã�™ã‚‹å ´å�ˆã�«ã�¯ï¼Œæ·»å—ã‚„å€¤ ã‚’æ›¸ã��è¾¼ã‚“ã� ã‚Šï¼Œèªã�¿å‡ºã�—ã�Ÿã‚Šã�™ã‚‹å‰�ã�«ï¼Œå¸¸ã�«æ˜Žç¤ºçš„ã�« encode/decode ã‚’è¡Œ ã�†å¿…è¦�ã�Œã�‚ã‚‹ï¼Ž</p>
<p>ã�“ã�® &quot;Juman::DB_File&quot; ã‚¯ãƒ©ã‚¹ã�¯ï¼Œç‰¹å®šã�®æ–‡å—ã‚³ãƒ¼ãƒ‰ã�§ä¿�å˜ã�•ã‚Œã�¦ã�„ã‚‹ãƒ‡ãƒ¼ ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’æ‰±ã�†ã�Ÿã‚�ã�«ï¼Œé€�é�Žçš„ã�« encode/decode ã‚’è¡Œã�†ï¼Ž</p> <h2>ENCODING</h2>
<p>ã�“ã�®ã‚¯ãƒ©ã‚¹ã‚’åˆ©ç”¨ã�™ã‚‹æ™‚ã�¯ï¼Œãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ã�¨ã�®å…¥å‡ºåŠ›æ™‚ã�«ä½¿ã�†æ–‡å—ã‚³ãƒ¼ãƒ‰ã‚’ï¼Œ &quot;encoding&quot; ãƒ—ãƒ©ã‚°ãƒžã�§æŒ‡å®šã�™ã‚‹ï¼Ž&quot;encoding&quot; ãƒ—ãƒ©ã‚°ãƒžã�«ã‚ˆã‚‹æŒ‡å®šã�Œå˜åœ¨ã�— ã�ªã�„å ´å�ˆã�¯ï¼Œã�¾ã�£ã�Ÿã��å¤‰æ�›ã‚’è¡Œã‚�ã�ªã�„ï¼Ž</p> <h2>SEE ALSO</h2>
<ul> <li>DB_File</li> <li>perltie</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> åœŸå±‹ é›…ç¨” &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 20:</dt> 
<dd>Non-ASCII character seen before =encoding in '$hash{&quot;æ·»å—&quot;}'. Assuming CP1252</dd> 
<dt>Around line 102:</dt> 
<dd>=over without closing =back</dd>
</dl>
