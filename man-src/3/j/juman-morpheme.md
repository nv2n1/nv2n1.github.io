---
title: "Juman::Morpheme(3)"
name: "juman-morpheme"
section: "3"
letter: "j"
url: "/docs/linux/man/3-juman-morpheme/"
description: "Juman::Morpheme – å½¢æ…‹ç´ ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆ in Juman"
---

<p>Juman::Morpheme – å½¢æ…‹ç´ ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆ in Juman</p> <h2>SYNOPSIS</h2>
<pre><code>  $m = new Juman::Morpheme( "è§£æž� ã�‹ã�„ã�›ã�� è§£æž� å��è©ž 6 ã‚µå¤‰å��è©ž 2 * 0 * 0" );</code></pre><h2>DESCRIPTION</h2>
<p>å½¢æ…‹ç´ ã�®å�„ç¨®æƒ…å ±ã‚’ä¿�æŒ�ã�™ã‚‹ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆï¼Ž</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( SPEC, ID )</dt> 
<dd>ç¬¬1å¼•æ•° <i>SPEC</i> ã�« Juman ã�®å‡ºåŠ›ã‚’ä»£å…¥ã�—ã�¦å‘¼ã�³å‡ºã�™ã�¨ï¼Œã��ã�®è¡Œã�®å†…å®¹ã‚’è§£ æž�ã�—ï¼Œç›¸å½“ã�™ã‚‹å½¢æ…‹ç´ ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆã‚’ç”Ÿæˆ�ã�™ã‚‹ï¼Ž</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>midasi</dt> 
<dd>å½¢æ…‹ç´ ã�®è¦‹å‡ºã�—ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>yomi</dt> 
<dd>å½¢æ…‹ç´ ã�®èªã�¿ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>genkei</dt> 
<dd>å½¢æ…‹ç´ ã�®åŽŸå½¢ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>hinsi</dt> 
<dd>å½¢æ…‹ç´ ã�®å“�è©žã‚’è¿”ã�™ï¼Ž</dd> 
<dt>hinsi_id</dt> 
<dd>å½¢æ…‹ç´ ã�®å“�è©žç•ªå�·ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>bunrui</dt> 
<dd>å½¢æ…‹ç´ ã�®ç´°åˆ†é¡žã‚’è¿”ã�™ï¼Ž</dd> 
<dt>bunrui_id</dt> 
<dd>å½¢æ…‹ç´ ã�®ç´°åˆ†é¡žç•ªå�·ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>katuyou1</dt> 
<dd>å½¢æ…‹ç´ ã�®æ´»ç”¨åž‹ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>katuyou1_id</dt> 
<dd>å½¢æ…‹ç´ ã�®æ´»ç”¨åž‹ç•ªå�·ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>katuyou2</dt> 
<dd>å½¢æ…‹ç´ ã�®æ´»ç”¨å½¢ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>katuyou2_id</dt> 
<dd>å½¢æ…‹ç´ ã�®æ´»ç”¨å½¢ç•ªå�·ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>imis</dt> 
<dd>å½¢æ…‹ç´ ã�®æ„�å‘³æƒ…å ±ã‚’è¿”ã�™ï¼Žæ„�å‘³æƒ…å ±ã�¯ï¼ŒJuman ã�« &quot;-e2&quot; ã‚ªãƒ—ã‚·ãƒ§ãƒ³ã‚’æŒ‡å®šã�— ã�¦å®Ÿè¡Œã�™ã‚‹ã�¨å¾—ã‚‰ã‚Œã‚‹ï¼Ž</dd> 
<dt>push_imis</dt> 
<dd>æ„�å‘³æƒ…å ±ã‚’è¿½åŠ ã�™ã‚‹ï¼Ž</dd> 
<dt>repname</dt> 
<dd>å½¢æ…‹ç´ ã�®ä»£è¡¨è¡¨è¨˜ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>repnames</dt> 
<dd>å½¢æ…‹ç´ ã�®ä»£è¡¨è¡¨è¨˜ï¼ˆæ›–æ˜§æ€§ã�Œã�‚ã‚‹å ´å�ˆã�¯ã€Œ?ã€�ã�§é€£çµ�ï¼‰ã‚’è¿”ã�™ï¼Ž å¼•æ•°(â‰ 0)ã‚’ä¸Žã�ˆã‚‹ã�¨ã€�éŸ³è¨“è§£æ¶ˆã�—ã�Ÿå ´å�ˆã�®æ›–æ˜§æ€§ã�¯ç„¡è¦–ã�™ã‚‹.</dd> 
<dt>get_doukei_reps</dt> 
<dd>å½¢æ…‹ç´ ã�®å�Œåž‹ç•°ç¾©èªžã�®ä»£è¡¨è¡¨è¨˜ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>make_repname</dt> 
<dd>å½¢æ…‹ç´ ã�®ä»£è¡¨è¡¨è¨˜ã‚’ä½œã‚‹ï¼Ž</dd> 
<dt>kanou_dousi</dt> 
<dd>å½¢æ…‹ç´ ã�®å�¯èƒ½å‹•è©žã‚’è¿”ã�™ï¼Ž</dd> 
<dt>push_doukei( DOUKEI )</dt> 
<dd>å�Œå½¢ç•°ç¾©èªž <i>DOUKEI</i> ã‚’ç™»éŒ²ã�™ã‚‹ï¼Ž</dd> 
<dt>doukei</dt> 
<dd>å½¢æ…‹ç´ ã�®å�Œå½¢ç•°ç¾©èªžã�®ãƒªã‚¹ãƒˆã‚’è¿”ã�™ï¼Ž</dd> 
<dt>id</dt> 
<dd>ã‚³ãƒ³ã‚¹ãƒˆãƒ©ã‚¯ã‚¿ã‚’å‘¼ã�³å‡ºã�—ã�Ÿã�¨ã��ã�«æŒ‡å®šã�—ã�Ÿ ID ã‚’è¿”ã�™ï¼Ž</dd> 
<dt>spec</dt> 
<dd>å½¢æ…‹ç´ ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆã‚’æ–‡å—åˆ—ã�«å¤‰æ�›ã�™ã‚‹ï¼Ž</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Juman::Katuyou</li> <li>Juman::KULM::Morpheme</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt> åœŸå±‹ é›…ç¨” &lt;tsuchiya@pine.kuee.kyoto-u.ac.jp&gt;</dt> 

</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 11:</dt> 
<dd>Non-ASCII character seen before =encoding in 'å½¢æ…‹ç´ ã‚ªãƒ–ã‚¸ã‚§ã‚¯ãƒˆ'. Assuming CP1252</dd> 
<dt>Around line 377:</dt> 
<dd>=over without closing =back</dd>
</dl>
