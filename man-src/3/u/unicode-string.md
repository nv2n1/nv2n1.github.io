---
title: "Unicode::String(3)"
name: "unicode-string"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-string/"
description: "Unicode::String – String of Unicode characters (UTF-16BE)"
---

<p>Unicode::String – String of Unicode characters (UTF-16BE)</p> <h2>SYNOPSIS</h2>
<pre><code> use Unicode::String qw(utf8 latin1 utf16be);
 $u = utf8("string");
 $u = latin1("string");
 $u = utf16be("\0s\0t\0r\0i\0n\0g");
 print $u-&gt;utf32be;   # 4 byte characters
 print $u-&gt;utf16le;   # 2 byte characters + surrogates
 print $u-&gt;utf8;      # 1-4 byte characters</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Unicode::String&quot; object represents a sequence of Unicode characters. Methods are provided to convert between various external formats (encodings) and &quot;Unicode::String&quot; objects, and methods are provided for common string manipulations.</p>
<p>The functions <b>utf32be()</b>, <b>utf32le()</b>, <b>utf16be()</b>, <b>utf16le()</b>, <b>utf8()</b>, <b>utf7()</b>, <b>latin1()</b>, <b>uhex()</b>, <b>uchr()</b> can be imported from the &quot;Unicode::String&quot; module and will work as constructors initializing strings of the corresponding encoding.</p>
<p>The &quot;Unicode::String&quot; objects overload various operators, which means that they in most cases can be treated like plain strings.</p>
<p>Internally a &quot;Unicode::String&quot; object is represented by a string of 2 byte numbers in network byte order (big-endian). This representation is not visible by the API provided, but it might be useful to know in order to predict the efficiency of the provided methods.</p> <h3>METHODS</h3> <h3>Class methods</h3>
<p>The following class methods are available:</p>
<dl> 
<dt>Unicode::String-&gt;stringify_as</dt> 
 
<dt>Unicode::String-&gt;stringify_as( $enc )</dt> 
<dd>This method is used to specify which encoding will be used when &quot;Unicode::String&quot; objects are implicitly converted to and from plain strings. <p>If an argument is provided it sets the current encoding. The argument should have one of the following: &quot;ucs4&quot;, &quot;utf32&quot;, &quot;utf32be&quot;, &quot;utf32le&quot;, &quot;ucs2&quot;, &quot;utf16&quot;, &quot;utf16be&quot;, &quot;utf16le&quot;, &quot;utf8&quot;, &quot;utf7&quot;, &quot;latin1&quot; or &quot;hex&quot;. The default is &quot;utf8&quot;.</p> <p>The <b>stringify_as()</b> method returns a reference to the current encoding function.</p> </dd> 
<dt>$us = Unicode::String-&gt;new</dt> 
 
<dt>$us = Unicode::String-&gt;new( $initial_value )</dt> 
<dd>This is the object constructor. Without argument, it creates an empty &quot;Unicode::String&quot; object. If an $initial_value argument is given, it is decoded according to the specified <b>stringify_as()</b> encoding, UTF-8 by default. <p>In general it is recommended to import and use one of the encoding specific constructor functions instead of invoking this method.</p> </dd>
</dl> <h3>Encoding methods</h3>
<p>These methods get or set the value of the &quot;Unicode::String&quot; object by passing strings in the corresponding encoding. If a new value is passed as argument it will set the value of the &quot;Unicode::String&quot;, and the previous value is returned. If no argument is passed then the current value is returned.</p>
<p>呯⁩汬畳瑲慴攠瑨攠敮捯摩湧猠睥⁳桯眠桯眠瑨攠㈠捨慲慣瑥爠獡浰汥⁳瑲楮 潦•땭∠⡭楣牯⁭整敲⤠楳⁥湣潤敤⁦潲⁥慣栠潮攮</p>
<p>㵯癥爠</p>
<p>㵩瑥洠⑵猭㹵瑦㌲扥</p>
<p>㵩瑥洠⑵猭㹵瑦㌲扥⠠⑮敷癡氠</p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴳ㈠敮捯摩湧⁷楴栠批瑥猠楮⁢楧 敮摩慮⁯牤敲⸠⁔桥⁳慭灬攠⊵洢⁩猠≜ぜぜぜ硂㕜ぜぜね∠楮⁴桩猠敮捯摩湧</p>
<p>䅬瑥牮慴楶攠湡浥猠景爠瑨楳⁭整桯搠慲攠畴昳㈨⤠慮搠畣猴⠩</p>
<p>㵩瑥洠⑵猭㹵瑦㌲汥</p>
<p>㵩瑥洠⑵猭㹵瑦㌲汥⠠⑮敷癡氠</p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴳ㈠敮捯摩湧⁷楴栠批瑥猠楮⁬楴瑬 敮摩慮⁯牤敲⸠⁔桥⁳慭灬攠⊵洢⁩猠楳•屸䈵尰尰尰浜ぜぜ〢⁩渠瑨楳⁥湣潤楮朮</p>
<p>㵩瑥洠⑵猭㹵瑦ㄶ扥</p>
<p>㵩瑥洠⑵猭㹵瑦ㄶ扥⠠⑮敷癡氠</p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴱ㘠敮捯摩湧⁷楴栠批瑥猠楮⁢楧 敮摩慮⁯牤敲⸠周攠獡浰汥•땭∠楳•尰屸䈵尰洢⁩渠瑨楳⁥湣潤楮朮</p>
<p>䅬瑥牮慴楶攠湡浥猠景爠瑨楳⁭整桯搠慲攠畴昱㘨⤠慮搠畣猲⠩</p>
<p>䥦⁴桥⁳瑲楮朠灡獳敤⁴漠畴昱㙢攨⤠獴慲瑳⁷楴栠瑨攠啮楣潤攠批瑥⁯牤敲 浡牫⁩渠汩瑴汥⁥湤楡渠潲摥爬⁴桥⁲敳畬琠楳⁡猠楦⁵瑦ㄶ汥⠩⁷慳⁣慬汥 楮獴敡搮</p>
<p>㵩瑥洠⑵猭㹵瑦ㄶ汥</p>
<p>㵩瑥洠⑵猭㹵瑦ㄶ汥⠠⑮敷癡氠</p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴱ㘠敮捯摩湧⁷楴栠批瑥猠楮 汩瑴汥⁥湤楡渠潲摥爮†周攠獡浰汥•땭∠楳⁩猠≜硂㕜ね尰∠楮⁴桩 敮捯摩湧⸠⁔桩猠楳⁴桥⁥湣潤楮朠畳敤⁢礠瑨攠䵩捲潳潦琠坩湤潷猠䅐䤮</p>
<p>䥦⁴桥⁳瑲楮朠灡獳敤⁴漠畴昱㙬攨⤠獴慲瑳⁷楴栠瑨攠啮楣潤攠批瑥⁯牤敲 浡牫⁩渠扩朠敮摩慮⁯牤敲Ⱐ瑨攠牥獵汴⁩猠慳⁩映畴昱㙬攨⤠睡猠捡汬敤 楮獴敡搮</p>
<p>㵩瑥洠⑵猭㹵瑦</p>
<p>㵩瑥洠⑵猭㹵瑦㠨․湥睶慬 </p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴸ⁥湣潤楮朮⁔桥⁳慭灬攠⊵洢⁩ ≜硃㉜硂㕭∠楮⁴桩猠敮捯摩湧</p>
<p>㵩瑥洠⑵猭㹵瑦</p>
<p>㵩瑥洠⑵猭㹵瑦㜨․湥睶慬 </p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁕呆ⴷ⁥湣潤楮朮⁔桥⁳慭灬攠⊵洢⁩ ∫䅌唭洢⁩渠瑨楳⁥湣潤楮朮</p>
<p>周攠啔䘭㜠敮捯摩湧⁯湬礠畳攠灬慩渠啓ⵁ千䥉⁣桡牡捴敲猠景爠瑨 敮捯摩湧⸠⁔桩猠浡步猠楴⁳慦攠景爠瑲慮獰潲琠瑨牯畧栠㠭扩琠獴物灰楮 灲潴潣潬献†䍨慲慣瑥牳⁯畴獩摥⁴桥⁕匭䅓䍉䤠牡湧攠慲攠扡獥㘴ⵥ湣潤敤 慮搠✫✠楳⁵獥搠慳⁡渠敳捡灥⁣桡牡捴敲⸠⁔桥⁕呆ⴷ⁥湣潤楮朠楳 摥獣物扥搠楮⁒䙃‱㘴㈮</p>
<p>䥦⁴桥 杬潢慬⤠癡物慢汥․啮楣潤攺㩓瑲楮机㩕呆㝟佐呉低䅌彄䥒䕃呟䍈䅒 楳⁔剕䔬⁴桥渠愠睩摥爠牡湧攠潦⁣桡牡捴敲猠慲攠敮捯摥搠慳⁴桥浳敬癥献 䥴⁩猠敶敮⁔剕䔠批⁤敦慵汴⸠⁔桥⁣桡牡捴敲猠慦晥捴敤⁢礠瑨楳⁡牥</p>
<p>†‡•‣․‥…‪※‼‽‾⁀⁛⁝⁞ ⁠⁻⁼⁽</p>
<p>㵩瑥洠⑵猭㹬慴楮</p>
<p>㵩瑥洠⑵猭㹬慴楮ㄨ․湥睶慬 </p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠楮⁴桥⁉协ⴸ㠵㤭ㄠ敮捯摩湧⸠周攠獡浰汥•땭∠楳 ≜硂㕭∠楮⁴桩猠敮捯摩湧</p>
<p>䍨慲慣瑥牳⁯畴獩摥⁴桥•屸〰∠⸮•屸䙆∠牡湧攠慲攠獩浰汹⁲敭潶敤⁦牯 瑨攠牥瑵牮⁶慬略⁯映瑨攠污瑩渱⠩⁭整桯搮†䥦⁹潵⁷慮琠浯牥⁣潮瑲潬 潶敲⁴桥⁭慰灩湧⁦牯洠啮楣潤攠瑯⁉协ⴸ㠵㤭ㄬ⁵獥⁴桥⁃㱕湩捯摥㨺䵡瀸 捬慳献†周楳⁩猠慬獯⁴桥⁷慹⁴漠摥慬⁷楴栠潴桥爠㠭扩琠捨慲慣瑥爠獥瑳</p>
<p>㵩瑥洠⑵猭㹨數</p>
<p>㵩瑥洠⑵猭㹨數⠠⑮敷癡氠</p>
<p>周攠獴物湧⁰慳獥搠獨潵汤⁢攠灬慩渠䅓䍉䤠睨敲攠敡捨⁕湩捯摥⁣桡牡捴敲 楳⁲数牥獥湴敤⁢礠瑨攠≕⭘塘堢⁳瑲楮朠慮搠獥灡牡瑥搠批⁡⁳楮杬攠獰慣 捨慲慣瑥爮†周攠≕⬢⁰牥晩砠楳⁯灴楯湡氠睨敮⁳整瑩湧⁴桥⁶慬略⸠⁔桥 獡浰汥•땭∠楳•唫〰戵⁕⬰〶搢⁩渠瑨楳⁥湣潤楮朮</p>
<p>㵢慣</p>
<p>㵨敡搲⁓瑲楮朠佰敲慴楯湳</p>
<p>周攠景汬潷楮朠浥瑨潤猠慲攠慶慩污扬攺</p>
<p>㵯癥爠</p>
<p>㵩瑥洠⑵猭㹡獟獴物湧</p>
<p>䍯湶敲瑳⁡⁃㱕湩捯摥㨺却物湧㸠瑯⁡⁰污楮⁳瑲楮朠慣捯牤楮朠瑯⁴桥 獥瑴楮朠潦⁳瑲楮杩晹彡猨⤮†周攠摥晡畬琠獴物湧楦祟慳⠩⁥湣潤楮朠楳 ≵瑦㠢</p>
<p>㵩瑥洠⑵猭㹡獟湵</p>
<p>䍯湶敲瑳⁡⁃㱕湩捯摥㨺却物湧㸠瑯⁡⁮畭扥爮†䍵牲敮瑬礠潮汹⁴桥⁤楧楴 楮⁴桥⁲慮来‰砳〠⸮‰砳㤠慲攠牥捯杮楺敤⸠⁔桥⁰污渠楳⁴漠敶敮瑵慬汹 獵灰潲琠慬氠啮楣潤攠摩杩琠捨慲慣瑥牳</p>
<p>㵩瑥洠⑵猭㹡獟扯潬</p>
<p>䍯湶敲瑳⁡⁃㱕湩捯摥㨺却物湧㸠瑯⁡⁢潯汥慮⁶慬略⸠⁏湬礠瑨攠敭灴 獴物湧⁩猠䙁䱓䔮†䄠獴物湧⁣潮獩獴楮朠潦⁯湬礠瑨攠捨慲慣瑥爠唫〰㌰⁩ 捯湳楤敲敤⁔剕䔬⁥癥渠楦⁐敲氠捯湳楤敲•〢⁴漠扥⁆䅌卅</p>
<p>㵩瑥洠⑵猭㹲数敡琨․捯畮琠</p>
<p>剥瑵牮猠愠湥眠䌼啮楣潤攺㩓瑲楮朾⁷桥牥⁴桥⁣潮瑥湴⁯映⑵猠楳⁲数敡瑥 ④潵湴⁴業敳⸠⁔桩猠潰敲慴楯渠楳⁡汳漠潶敲汯慤敤⁡猺</p>
<p>†⑵猠砠④潵湴</p>
<p>㵩瑥洠⑵猭㹣潮捡琨․潴桥牟獴物湧 </p>
<p>䍯湣慴敮慴敳⁴桥⁳瑲楮朠⑵猠慮搠瑨攠獴物湧․潴桥牟獴物湧⸠⁉ ⑯瑨敲彳瑲楮朠楳⁮潴⁡渠䌼啮楣潤攺㩓瑲楮朾⁯扪散琬⁴桥渠楴⁩猠晩牳 灡獳敤⁴漠瑨攠啮楣潤攺㩓瑲楮札㹮敷⁣潮獴牵捴潲⁦畮捴楯渮†周楳 潰敲慴楯渠楳⁡汳漠潶敲汯慤敤⁡猺</p>
<p>†⑵猠⸠⑯瑨敲彳瑲楮</p>
<p>㵩瑥洠⑵猭㹡灰敮搨․潴桥牟獴物湧 </p>
<p>䅰灥湤猠瑨攠獴物湧․潴桥牟獴物湧⁴漠瑨攠癡汵攠潦․畳⸠⁉ ⑯瑨敲彳瑲楮朠楳⁮潴⁡渠䌼啮楣潤攺㩓瑲楮朾⁯扪散琬⁴桥渠楴⁩猠晩牳 灡獳敤⁴漠瑨攠啮楣潤攺㩓瑲楮札㹮敷⁣潮獴牵捴潲⁦畮捴楯渮†周楳 潰敲慴楯渠楳⁡汳漠潶敲汯慤敤⁡猺</p>
<p>†⑵猠⸽․潴桥牟獴物湧</p>
<p>㵩瑥洠⑵猭㹣潰</p>
<p>剥瑵牮猠愠捯灹⁯映瑨攠捵牲敮琠䌼啮楣潤攺㩓瑲楮朾⁯扪散琮†周楳 潰敲慴楯渠楳⁯癥牬潡摥搠慳⁴桥⁡獳楧湭敮琠潰敲慴潲</p>
<p>㵩瑥洠⑵猭㹬敮杴</p>
<p>剥瑵牮猠瑨攠汥湧瑨⁯映瑨攠䌼啮楣潤攺㩓瑲楮朾⸠⁓畲牯条瑥⁰慩牳⁡牥 獴楬氠捯畮瑥搠慳′</p>
<p>㵩瑥洠⑵猭㹢祴敳睡</p>
<p>周楳⁭整桯搠睩汬⁳睡瀠瑨攠批瑥猠楮⁴桥⁩湴敲湡氠牥灲敳敮瑡瑩潮⁯映瑨 䌼啮楣潤攺㩓瑲楮朾⁯扪散琮</p>
<p>啮楣潤攠牥獥牶攠瑨攠捨慲慣瑥爠唫䙅䙆⁣桡牡捴敲⁡猠愠批瑥⁯牤敲⁭慲欮 周楳⁷潲歳⁢散慵獥⁴桥⁳睡灰敤⁣桡牡捴敲Ⱐ唫䙆䙅Ⱐ楳⁲敳敲癥搠瑯⁮潴 扥⁶慬楤⸠⁆潲⁳瑲楮杳⁴桡琠桡癥⁴桥⁢祴攠潲摥爠浡牫⁡猠瑨攠晩牳 捨慲慣瑥爬⁷攠捡渠杵慲慮瑹⁴漠来琠瑨攠批瑥⁯牤敲⁲楧桴⁷楴栠瑨 景汬潷楮朠捯摥</p>
<p>†․畳瑲ⴾ批瑥獷慰⁩映⑵獴爭㹯牤‽㴠へ䙆䙅</p>
<p>㵩瑥洠⑵猭㹵湰慣</p>
<p>剥瑵牮猠愠汩獴⁯映楮瑥来牳⁥慣栠牥灲敳敮瑩湧⁡渠啃匭㈠捨慲慣瑥爠捯摥</p>
<p>㵩瑥洠⑵猭㹰慣欨⁀畣桲 </p>
<p>卥瑳⁴桥⁶慬略⁯映⑵猠慳⁡⁳敱略湣攠潦⁕䍓ⴲ⁣桡牡捴敲猠睩瑨⁴桥 捨慲慣瑥牳⁣潤敳⁧楶敮⁡猠灡牡浥瑥爮</p>
<p>㵩瑥洠⑵猭㹯牤</p>
<p>剥瑵牮猠瑨攠捨慲慣瑥爠捯摥⁯映瑨攠晩牳琠捨慲慣瑥爠楮․畳⸠⁔桥⁯牤⠩ 浥瑨潤⁤敡汳⁷楴栠獵牲潧慴攠灡楲猬⁷桩捨⁧楶敳⁵猠愠牥獵汴⵲慮来⁯ へ〠⸮‰砱う䙆䘮†䥦⁴桥․畳⁳瑲楮朠楳⁥浰瑹Ⱐ畮摥映楳⁲整畲湥搮</p>
<p>㵩瑥洠⑵猭㹣桲⠠④潤攠</p>
<p>卥瑳⁴桥⁶慬略⁯映⑵猠瑯⁢攠愠獴物湧⁣潮瑡楮楮朠瑨攠捨慲慣瑥爠慳獩杮敤 捯摥․捯摥⸠⁔桥⁡牧畭敮琠④潤攠浵獴⁢攠慮⁩湴敧敲⁩渠瑨攠牡湧攠へ ⸮‰砱う䙆䘮†䥦⁴桥⁣潤攠楳⁧牥慴敲⁴桡渠へ䙆䙆⁴桥渠愠獵牲潧慴攠灡楲 捲敡瑥搮</p>
<p>㵩瑥洠⑵猭㹮慭</p>
<p>䥮⁳捡污爠捯湴數琠牥瑵牮猠瑨攠潦晩捩慬⁕湩捯摥⁮慭攠潦⁴桥⁦楲獴 捨慲慣瑥爠楮․畳⸠⁉渠慲牡礠捯湴數琠牥瑵牮猠瑨攠湡浥⁯映慬氠捨慲慣瑥牳 楮․畳⸠⁁汳漠獥攠䰼啮楣潤攺㩃桡牎慭放</p>
<p>㵩瑥洠⑵猭㹳畢獴爨․潦晳整 </p>
<p>㵩瑥洠⑵猭㹳畢獴爨․潦晳整Ⱐ⑬敮杴栠</p>
<p>㵩瑥洠⑵猭㹳畢獴爨․潦晳整Ⱐ⑬敮杴栬․獵扳琠</p>
<p>剥瑵牮猠愠獵戭獴物湧⁯映⑵献†坯牫猠獩浩污爠瑯⁴桥⁢畩汴楮⁳畢獴爨 晵湣瑩潮</p>
<p>㵩瑥洠⑵猭㹩湤數⠠⑯瑨敲 </p>
<p>㵩瑥洠⑵猭㹩湤數⠠⑯瑨敲Ⱐ⑰潳 </p>
<p>䱯捡瑥猠瑨攠灯獩瑩潮⁯映⑯瑨敲⁷楴桩渠⑵猬⁰潳獩扬礠獴慲瑩湧⁴桥 獥慲捨⁡琠灯獩瑩潮․灯献</p>
<p>㵩瑥洠⑵猭㹣桯</p>
<p>䍨潰猠潦映瑨攠污獴⁣桡牡捴敲⁯映⑵猠慮搠牥瑵牮猠楴 慳⁡ 䌼啮楣潤攺㩓瑲楮朾⁯扪散琩</p>
<p>㵢慣</p>
<p>㵨敡搱⁆啎䍔䥏乓</p>
<p>周攠景汬潷楮朠晵湣瑩潮猠慲攠灲潶楤敤⸠⁎潮攠潦⁴桥獥⁡牥⁥硰潲瑥搠批⁤敦慵汴</p>
<p>㵯癥爠</p>
<p>㵩瑥洠批瑥獷慰㈨․獴爬‮⸮ </p>
<p>周楳⁦畮捴楯渠睩汬⁳睡瀠㈠慮搠㈠批瑥猠楮⁴桥⁳瑲楮杳⁰慳獥搠慳 慲杵浥湴献†䥦⁴桩猠晵湣瑩潮⁩猠捡汬敤⁩渠癯楤⁣潮瑥硴 瑨敮⁩琠睩汬⁭潤楦礠楴猠慲杵浥湴猠楮⵰污捥⸠⁏瑨敲睩獥Ⱐ瑨攠獷慰灥 獴物湧猠慲攠牥瑵牮敤</p>
<p>㵩瑥洠批瑥獷慰㐨․獴爬‮⸮ </p>
<p>周攠批瑥獷慰㐠晵湣瑩潮⁷潲歳⁳業楬慲⁴漠批瑥獷慰㈬⁢畴⁷楬氠牥癥牳 瑨攠潲摥爠潦‴⁡湤‴⁢祴敳</p>
<p>㵩瑥洠污瑩渱⠠⑳瑲 </p>
<p>㵩瑥洠畴昷⠠⑳瑲 </p>
<p>㵩瑥洠畴昸⠠⑳瑲 </p>
<p>㵩瑥洠畴昱㙬攨․獴爠</p>
<p>㵩瑥洠畴昱㙢攨․獴爠</p>
<p>㵩瑥洠畴昳㉬攨․獴爠</p>
<p>㵩瑥洠畴昳㉢攨․獴爠</p>
<p>䍯湳瑲畣瑯爠晵湣瑩潮猠景爠瑨攠癡物潵猠啮楣潤攠敮捯摩湧献†周敳攠牥瑵牮 湥眠䌼啮楣潤攺㩓瑲楮朾⁯扪散瑳⸠⁔桥⁰牯癩摥搠慲杵浥湴⁳桯畬搠扥 敮捯摥搠捯牲敳灯湤楮杬礮</p>
<p>㵩瑥洠畨數⠠⑳瑲 </p>
<p>䍯湳瑲畣瑳⁡⁮敷⁃㱕湩捯摥㨺却物湧㸠潢橥捴⁦牯洠愠獴物湧⁯映桥 癡汵敳⸠⁓敥⁨數⠩⁭整桯搠慢潶攠景爠摥獣物灴楯渠潦⁴桥⁦潲浡琮</p>
<p>㵩瑥洠畣桡爨․湵洠</p>
<p>䍯湳瑲畣瑳⁡⁮敷⁯湥⁣桡牡捴敲⁃㱕湩捯摥㨺却物湧㸠潢橥捴⁦牯洠 啮楣潤攠捨慲慣瑥爠捯摥⸠⁔桩猠睯牫猠獩浩污爠瑯⁰敲氧猠扵楬瑩渠捨爨 晵湣瑩潮</p>
<p>㵢慣</p>
<p>㵨敡搱⁓䕅⁁䱓</p>
<p>䰼啮楣潤攺㩃桡牎慭放 䰼啮楣潤攺㩍慰㠾</p>
<p>䰼桴瑰㨯⽷睷⹵湩捯摥⹯牧⼾</p>
<p>䰼灥牬畮楣潤放</p>
<p>㵨敡搱⁃佐奒䥇䡔</p>
<p>䍯灹物杨琠ㄹ㤷ⴲ〰〬㈰〵⁇楳汥⁁慳</p>
<p>周楳⁬楢牡特⁩猠晲敥⁳潦瑷慲攻⁹潵⁣慮⁲敤楳瑲楢畴攠楴⁡湤⽯ 浯摩晹⁩琠畮摥爠瑨攠獡浥⁴敲浳⁡猠健牬⁩瑳敬昮</p>
<p>㵣畴</p>
<p>⌠卯浥⁯汤⁣潤攠瑨慴⁩猠湯琠畳敤⁡湹⁭潲攠⡢散慵獥⁴桥⁭整桯摳⁡牥 ⌠湯眠業灬敭敮瑥搠慳⁘匩⁡湤⁷桩捨⁉⁤楤⁮潴⁷慮琠瑯⁴桲潷⁡睡礠祥琮</p>
<p>獵戠畣猴彩湰敲</p>
<p>††浹․獥汦‽⁳桩晴 ††畮汥獳 牥映⑳敬昩⁻ ७礠⑵‽⁮敷⁕湩捯摥㨺却物湧 त甭㹵捳㐨⑳敬昩 ॲ整畲渠⑵ †† ††浹․潬搠㴠灡捫⠢个∬․獥汦ⴾ潲搩 ††楦 䁟⤠ त⑳敬映㴠∢ ०潲 畮灡捫⠢个∬⁳桩晴⤩⁻ ठ†․獥汦ⴾ慰灥湤⡵捨爨⑟⤩ ॽ †† ††⑯汤</p>
<p>獵戠畴昸彩湰敲</p>
<p>††浹․獥汦‽⁳桩晴 ††畮汥獳 牥映⑳敬昩⁻ ण⁡捴⁡猠捴潲 ७礠⑵‽⁮敷⁕湩捯摥㨺却物湧 त甭㹵瑦㠨⑳敬昩 ॲ整畲渠⑵ ††</p>
<p>††浹․潬搻 ††楦 摥晩湥搨␤獥汦⤠☦⁤敦楮敤⁷慮瑡牲慹⤠ ण⁥湣潤攠啔䘭 ७礠⑵挻 ०潲․畣 畮灡捫⠢渪∬․⑳敬昩⤠ ठ†⁩映⠤畣‼‰砸〩⁻ उ⌠ㄠ批瑥⁲数牥獥湴慴楯 उ⑯汤‮㴠捨爨⑵挩 ठ†⁽⁥汳楦 ⑵挠㰠へ㠰〩⁻ उ⌠㈠批瑥⁲数牥獥湴慴楯 उ⑯汤‮㴠捨爨へ䌰⁼ ⑵挠㸾‶⤩‮ ††††††††††††捨爨へ㠰⁼ ⑵挠☠へ㍆⤩ ठ†⁽⁥汳攠 उ⌠㌠批瑥⁲数牥獥湴慴楯 उ⑯汤‮㴠捨爨へ䔰⁼ ⑵挠㸾‱㈩⤠ उ††††捨爨へ㠰⁼ ⠤畣‾㸠㘩…‰砳䘩⤠ उॣ桲⠰砸〠簠⠤畣…‰砳䘩⤻ ठ†⁽ ॽ ††</p>
<p>††楦 䁟⤠ ३映⡤敦楮敤․彛そ⤠ ठ†․⑳敬映㴠∢ ठ†⁭礠③祴敳‽⁳桩晴 ठ†․批瑥猠㵾⁳⽞孜㈰〭尲㜷崫⼯㬠‣⁣慮❴⁳瑡牴⁷楴栠㄰硸硸硸 ठ†⁷桩汥 汥湧瑨․批瑥猩⁻ उ楦 ③祴敳‽縠猯帨孜〰〭就㜷崫⤯⼩⁻ उ††␤獥汦‮㴠灡捫⠢渪∬⁵湰慣欨≃⨢Ⱐ␱⤩ उ素敬獩映⠤批瑥猠㵾⁳⽞⡛尳〰ⵜ㌳㝝⤨孜㈰〭尲㜷崩⼯⤠ उ††浹⠤戱Ⱔ戲⤠㴠⡯牤⠤ㄩⰠ潲搨␲⤩ उ††␤獥汦‮㴠灡捫⠢渢Ⱐ⠨③ㄠ☠へㅆ⤠㰼‶⤠簠⠤戲…‰砳䘩⤻ उ素敬獩映⠤批瑥猠㵾⁳⽞⡛尳㐰ⵜ㌵㝝⤨孜㈰〭尲㜷崩⡛尲〰ⵜ㈷㝝⤯⼩⁻ उ††浹⠤戱Ⱔ戲Ⱔ戳⤠㴠⡯牤⠤ㄩⰠ潲搨␲⤬⁯牤⠤㌩⤻ उ††␤獥汦‮㴠灡捫⠢渢Ⱐ⠨③ㄠ☠へう⤠㰼‱㈩⁼ ††††††††††††††††††††⠨③㈠☠へ㍆⤠㰼†㘩⁼ उउ†††† ③㌠☠へ㍆⤩ उ素敬獥⁻ उ††捲潡欠≂慤⁕呆ⴸ⁤慴愢 उ ठ†⁽ ॽ⁥汳攠 ठ†․⑳敬映㴠畮摥昻 ॽ ††</p>
<p>††⑯汤</p>
<p>獵戠污瑩渱彩湰敲</p>
<p>††浹․獥汦‽⁳桩晴 ††畮汥獳 牥映⑳敬昩⁻ ण⁡捴⁡猠捴潲 ७礠⑵‽⁮敷⁕湩捯摥㨺却物湧 त甭㹬慴楮ㄨ⑳敬昩 ॲ整畲渠⑵ ††</p>
<p>††浹․潬搻 ††⌠塘堺⁳桯畬搠牥慬汹⁣桥捫⁴桡琠湯湥⁯映瑨攠捨慲猠㸠㈵ ††⑯汤‽⁰慣欨≃⨢Ⱐ畮灡捫⠢渪∬․⑳敬昩⤠楦⁤敦楮敤․⑳敬昻</p>
<p>††楦 䁟⤠ ण⁳整⁴桥⁶慬略 ३映⡤敦楮敤․彛そ⤠ ठ†․⑳敬映㴠灡捫⠢渪∬⁵湰慣欨≃⨢Ⱐ⑟嬰崩⤻ ॽ⁥汳攠 ठ†․⑳敬映㴠畮摥昻 ॽ †† ††⑯汤</p>
