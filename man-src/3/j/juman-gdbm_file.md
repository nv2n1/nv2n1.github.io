---
title: "Juman::GDBM_File(3)"
name: "juman-gdbm_file"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-gdbm_file/"
description: "Juman::GDBM_File – Wrapper class of GDBM_File"
---

<p>Juman::GDBM_File – Wrapper class of GDBM_File</p> <h2>SYNOPSIS</h2>
<pre><code> use Juman::GDBM_File;
 use encoding "euc-jp";
 tie( %hash, 'Juman::GDBM_File', $dbfile, &amp;GDBM_WRCREAT, 0640 ) or die;
 $hash{"æ·»å—"} = "å€¤";
 while( my( $key, $value ) = each %hash ){
     print "$key:$value\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>Perl-5.8.x ã�¯å†…éƒ¨æ–‡å—ã‚³ãƒ¼ãƒ‰ã�¨ã�—ã�¦ Unicode ã‚’æŽ¡ç”¨ã�—ã�¦ã�„ã‚‹ï¼Žã��ã�®ã�Ÿã‚�ï¼Œæ—¥ æœ¬èªž EUC ã�§è¨˜è¿°ã�•ã‚Œã�Ÿãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’å�‚ç…§ã�™ã‚‹å ´å�ˆã�«ã�¯ï¼Œæ·»å—ã‚„å€¤ ã‚’æ›¸ã��è¾¼ã‚“ã� ã‚Šï¼Œèªã�¿å‡ºã�—ã�Ÿã‚Šã�™ã‚‹å‰�ã�«ï¼Œå¸¸ã�«æ˜Žç¤ºçš„ã�« encode/decode ã‚’è¡Œ ã�†å¿…è¦�ã�Œã�‚ã‚‹ï¼Ž</p>
<p>ã�“ã�® &quot;Juman::GDBM_File&quot; ã‚¯ãƒ©ã‚¹ã�¯ï¼Œç‰¹å®šã�®æ–‡å—ã‚³ãƒ¼ãƒ‰ã�§ä¿�å˜ã�•ã‚Œã�¦ã�„ã‚‹ãƒ‡ãƒ¼ ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’æ‰±ã�†ã�Ÿã‚�ã�«ï¼Œé€�é�Žçš„ã�« encode/decode ã‚’è¡Œã�†ï¼Ž</p> <h2>ENCODING</h2>
<p>ã�“ã�®ã‚¯ãƒ©ã‚¹ã‚’åˆ©ç”¨ã�™ã‚‹æ™‚ã�¯ï¼Œãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ã�¨ã�®å…¥å‡ºåŠ›æ™‚ã�«ä½¿ã�†æ–‡å—ã‚³ãƒ¼ãƒ‰ã‚’ï¼Œ &quot;encoding&quot; ãƒ—ãƒ©ã‚°ãƒžã�§æŒ‡å®šã�™ã‚‹ï¼Ž&quot;encoding&quot; ãƒ—ãƒ©ã‚°ãƒžã�«ã‚ˆã‚‹æŒ‡å®šã�Œå˜åœ¨ã�— ã�ªã�„å ´å�ˆã�¯ï¼Œã�¾ã�£ã�Ÿã��å¤‰æ�›ã‚’è¡Œã‚�ã�ªã�„ï¼Ž</p> <h2>CONSTRUCTOR</h2>
<p>&quot;GDBM_File&quot; ã�¨å�Œä¸€ã�®æ›¸å¼�ã�§ï¼Œé€£æƒ³é…�åˆ—ã‚’ä½œæˆ�ã�§ã��ã‚‹ï¼Ž</p>

<pre>    tie( %hash, 'Juman::GDBM_File', $dbfile, &amp;GDBM_WRCREAT, 0640 );
</pre>
<p>ç¬¬5å¼•æ•°ã�«ã�¯ï¼Œãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’æ–°è¦�ä½œæˆ�ã�™ã‚‹å ´å�ˆã�®ãƒ•ã‚¡ã‚¤ãƒ«å±žæ€§ã�ŒæŒ‡ å®šã�•ã‚Œã�¦ã�„ã‚‹ï¼Ž</p>
<p>ç¬¬5å¼•æ•°ã‚’çœ�ç•¥ã�—ã�Ÿå ´å�ˆã�¯ï¼Œ&quot;DB_File&quot; äº’æ�›ã�®æ›¸å¼�ã�Œä½¿ã‚�ã‚Œã�¦ã�„ã‚‹ã�¨è¦‹ã�ªã�•ã‚Œ ã‚‹ï¼Ž</p>

<pre>    tie( %hash, 'Juman::GDBM_File', $dbfile, &amp;O_CREAT );
</pre>
<p>ã�“ã�®å ´å�ˆï¼Œãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’é–‹ã��ãƒ¢ãƒ¼ãƒ‰ã‚’æŒ‡å®šã�—ã�¦ã�„ã‚‹ç¬¬4å¼•æ•°ã�«ã�¯ï¼Œ &quot;O_CREAT&quot;, &quot;O_RDWR&quot; ã�ªã�© &quot;DB_File&quot; å½¢å¼�ã�®ãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ã‚’é–‹ã��æ™‚ã�¨å�Œã�˜ æŒ‡å®šã‚’ä½¿ã�†ï¼Žãƒ‡ãƒ¼ã‚¿ãƒ™ãƒ¼ã‚¹ãƒ•ã‚¡ã‚¤ãƒ«ã‚’æ–°è¦�ä½œæˆ�ã�™ã‚‹å ´å�ˆã�®ãƒ•ã‚¡ã‚¤ãƒ«å±žæ€§ã�¯ï¼Œ &quot;umask&quot; ã�®è¿”ã‚Šå€¤ã�‹ã‚‰è‡ªå‹•çš„ã�«ç®—å‡ºã�•ã‚Œã‚‹ï¼Ž</p> <h2>SEE ALSO</h2>
<ul> <li>GDBM_File</li> <li>perltie</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> åœŸå±‹ é›…ç¨” &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 22:</dt> 
<dd>Non-ASCII character seen before =encoding in '$hash{&quot;æ·»å—&quot;}'. Assuming CP1252</dd> 
<dt>Around line 149:</dt> 
<dd>=over without closing =back</dd>
</dl>
