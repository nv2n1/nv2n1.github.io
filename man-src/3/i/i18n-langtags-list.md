---
title: "I18N::LangTags::List(3)"
name: "i18n-langtags-list"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i18n-langtags-list/"
description: "I18N::LangTags::List – tags and names for human languages"
---

<p>I18N::LangTags::List -- tags and names for human languages</p> <h2>SYNOPSIS</h2>
<pre><code>  use I18N::LangTags::List;
  print "Parlez-vous... ", join(', ',
      I18N::LangTags::List::name('elx') || 'unknown_language',
      I18N::LangTags::List::name('ar-Kw') || 'unknown_language',
      I18N::LangTags::List::name('en') || 'unknown_language',
      I18N::LangTags::List::name('en-CA') || 'unknown_language',
    ), "?\n";</code></pre><p>prints:</p><pre><code>  Parlez-vous... Elamite, Kuwait Arabic, English, Canadian English?</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a function I18N::LangTags::List::name( <i>langtag</i> )  that takes a language tag (see I18N::LangTags) and returns the best attempt at an English name for it, or undef if it can't make sense of the tag.</p>
<p>The function I18N::LangTags::List::name(...) is not exported.</p>
<p>This module also provides a function I18N::LangTags::List::is_decent( <i>langtag</i> ) that returns true iff the language tag is syntactically valid and is for general use (like &quot;fr&quot; or &quot;fr-ca&quot;, below). That is, it returns false for tags that are syntactically invalid and for tags, like &quot;aus&quot;, that are listed in brackets below. This function is not exported.</p>
<p>The map of tags-to-names that it uses is accessible as %I18N::LangTags::List::Name, and it's the same as the list that follows in this documentation, which should be useful to you even if you don't use this module.</p> <h2>ABOUT LANGUAGE TAGS</h2>
<p>Internet language tags, as defined in RFC 3066, are a formalism for denoting human languages. The two-letter ISO 639-1 language codes are well known (as &quot;en&quot; for English), as are their forms when qualified by a country code (&quot;en-US&quot;). Less well-known are the arbitrary-length non-ISO codes (like &quot;i-mingo&quot;), and the recently (in 2001) introduced three-letter ISO-639-2 codes.</p>
<p>Remember these important facts:</p>
<ul> <li>Language tags are not locale IDs. A locale ID is written with a &quot;_&quot; instead of a &quot;-&quot;, (almost?) always matches &quot;m/^\w\w_\w\w\b/&quot;, and <i>means</i> something different than a language tag. A language tag denotes a language. A locale ID denotes a language <i>as used in</i> a particular place, in combination with non-linguistic location-specific information such as what currency is used there. Locales <i>also</i> often denote character set information, as in &quot;en_US.ISO8859-1&quot;.</li> <li>Language tags are not for computer languages.</li> <li>&quot;Dialect&quot; is not a useful term, since there is no objective criterion for establishing when two language-forms are dialects of eachother, or are separate languages.</li> <li>Language tags are not case-sensitive. en-US, en-us, En-Us, etc., are all the same tag, and denote the same language.</li> <li>Not every language tag really refers to a single language. Some language tags refer to conditions: i-default (system-message text in English plus maybe other languages), und (undetermined language). Others (notably lots of the three-letter codes) are bibliographic tags that classify whole groups of languages, as with cus &quot;Cushitic (Other)&quot; (i.e., a language that has been classed as Cushtic, but which has no more specific code) or the even less linguistically coherent sai for &quot;South American Indian (Other)&quot;. Though useful in bibliography, <b>SUCH TAGS ARE NOT</b> <b>FOR GENERAL USE</b>. For further guidance, email me.</li> <li>Language tags are not country codes. In fact, they are often distinct codes, as with language tag ja for Japanese, and ISO 3166 country code &quot;.jp&quot; for Japan.</li>
</ul> <h2>LIST OF LANGUAGES</h2>
<p>The first part of each item is the language tag, between {...}. It is followed by an English name for the language or language-group. Language tags that I judge to be not for general use, are bracketed.</p>
<p>This list is in alphabetical order by English name of the language.</p>
<dl> 
<dt>{ab} : Abkhazian</dt> 
<dd>eq Abkhaz</dd> 
<dt>{ace} : Achinese</dt> 
 
<dt>{ach} : Acoli</dt> 
 
<dt>{ada} : Adangme</dt> 
 
<dt>{ady} : Adyghe</dt> 
<dd>eq Adygei</dd> 
<dt>{aa} : Afar</dt> 
 
<dt>{afh} : Afrihili</dt> 
<dd>(Artificial)</dd> 
<dt>{af} : Afrikaans</dt> 
 
<dt>[{afa} : Afro-Asiatic (Other)]</dt> 
 
<dt>{ak} : Akan</dt> 
<dd>(Formerly &quot;aka&quot;.)</dd> 
<dt>{akk} : Akkadian</dt> 
<dd>(Historical)</dd> 
<dt>{sq} : Albanian</dt> 
 
<dt>{ale} : Aleut</dt> 
 
<dt>[{alg} : Algonquian languages]</dt> 
<dd>NOT Algonquin!</dd> 
<dt>[{tut} : Altaic (Other)]</dt> 
 
<dt>{am} : Amharic</dt> 
<dd>NOT Aramaic!</dd> 
<dt>{i-ami} : Ami</dt> 
<dd>eq Amis. eq 'Amis. eq Pangca.</dd> 
<dt>[{apa} : Apache languages]</dt> 
 
<dt>{ar} : Arabic</dt> 
<dd>Many forms are mutually un-intelligible in spoken media. Notable forms: {ar-ae} UAE Arabic; {ar-bh} Bahrain Arabic; {ar-dz} Algerian Arabic; {ar-eg} Egyptian Arabic; {ar-iq} Iraqi Arabic; {ar-jo} Jordanian Arabic; {ar-kw} Kuwait Arabic; {ar-lb} Lebanese Arabic; {ar-ly} Libyan Arabic; {ar-ma} Moroccan Arabic; {ar-om} Omani Arabic; {ar-qa} Qatari Arabic; {ar-sa} Sauda Arabic; {ar-sy} Syrian Arabic; {ar-tn} Tunisian Arabic; {ar-ye} Yemen Arabic.</dd> 
<dt>{arc} : Aramaic</dt> 
<dd>NOT Amharic! NOT Samaritan Aramaic!</dd> 
<dt>{arp} : Arapaho</dt> 
 
<dt>{arn} : Araucanian</dt> 
 
<dt>{arw} : Arawak</dt> 
 
<dt>{hy} : Armenian</dt> 
 
<dt>{an} : Aragonese</dt> 
 
<dt>[{art} : Artificial (Other)]</dt> 
 
<dt>{ast} : Asturian</dt> 
<dd>eq Bable.</dd> 
<dt>{as} : Assamese</dt> 
 
<dt>[{ath} : Athapascan languages]</dt> 
<dd>eq Athabaskan. eq Athapaskan. eq Athabascan.</dd> 
<dt>[{aus} : Australian languages]</dt> 
 
<dt>[{map} : Austronesian (Other)]</dt> 
 
<dt>{av} : Avaric</dt> 
<dd>(Formerly &quot;ava&quot;.)</dd> 
<dt>{ae} : Avestan</dt> 
<dd>eq Zend</dd> 
<dt>{awa} : Awadhi</dt> 
 
<dt>{ay} : Aymara</dt> 
 
<dt>{az} : Azerbaijani</dt> 
<dd>eq Azeri <p>Notable forms: {az-arab} Azerbaijani in Arabic script; {az-cyrl} Azerbaijani in Cyrillic script; {az-latn} Azerbaijani in Latin script.</p> </dd> 
<dt>{ban} : Balinese</dt> 
 
<dt>[{bat} : Baltic (Other)]</dt> 
 
<dt>{bal} : Baluchi</dt> 
 
<dt>{bm} : Bambara</dt> 
<dd>(Formerly &quot;bam&quot;.)</dd> 
<dt>[{bai} : Bamileke languages]</dt> 
 
<dt>{bad} : Banda</dt> 
 
<dt>[{bnt} : Bantu (Other)]</dt> 
 
<dt>{bas} : Basa</dt> 
 
<dt>{ba} : Bashkir</dt> 
 
<dt>{eu} : Basque</dt> 
 
<dt>{btk} : Batak (Indonesia)</dt> 
 
<dt>{bej} : Beja</dt> 
 
<dt>{be} : Belarusian</dt> 
<dd>eq Belarussian. eq Byelarussian. eq Belorussian. eq Byelorussian. eq White Russian. eq White Ruthenian. NOT Ruthenian!</dd> 
<dt>{bem} : Bemba</dt> 
 
<dt>{bn} : Bengali</dt> 
<dd>eq Bangla.</dd> 
<dt>[{ber} : Berber (Other)]</dt> 
 
<dt>{bho} : Bhojpuri</dt> 
 
<dt>{bh} : Bihari</dt> 
 
<dt>{bik} : Bikol</dt> 
 
<dt>{bin} : Bini</dt> 
 
<dt>{bi} : Bislama</dt> 
<dd>eq Bichelamar.</dd> 
<dt>{bs} : Bosnian</dt> 
 
<dt>{bra} : Braj</dt> 
 
<dt>{br} : Breton</dt> 
 
<dt>{bug} : Buginese</dt> 
 
<dt>{bg} : Bulgarian</dt> 
 
<dt>{i-bnn} : Bunun</dt> 
 
<dt>{bua} : Buriat</dt> 
 
<dt>{my} : Burmese</dt> 
 
<dt>{cad} : Caddo</dt> 
 
<dt>{car} : Carib</dt> 
 
<dt>{ca} : Catalan</dt> 
<dd>eq Catalán. eq Catalonian.</dd> 
<dt>[{cau} : Caucasian (Other)]</dt> 
 
<dt>{ceb} : Cebuano</dt> 
 
<dt>[{cel} : Celtic (Other)]</dt> 
<dd>Notable forms: {cel-gaulish} Gaulish (Historical)</dd> 
<dt>[{cai} : Central American Indian (Other)]</dt> 
 
<dt>{chg} : Chagatai</dt> 
<dd>(Historical?)</dd> 
<dt>[{cmc} : Chamic languages]</dt> 
 
<dt>{ch} : Chamorro</dt> 
 
<dt>{ce} : Chechen</dt> 
 
<dt>{chr} : Cherokee</dt> 
<dd>eq Tsalagi</dd> 
<dt>{chy} : Cheyenne</dt> 
 
<dt>{chb} : Chibcha</dt> 
<dd>(Historical) NOT Chibchan (which is a language family).</dd> 
<dt>{ny} : Chichewa</dt> 
<dd>eq Nyanja. eq Chinyanja.</dd> 
<dt>{zh} : Chinese</dt> 
<dd>Many forms are mutually un-intelligible in spoken media. Notable forms: {zh-hans} Chinese, in simplified script; {zh-hant} Chinese, in traditional script; {zh-tw} Taiwan Chinese; {zh-cn} PRC Chinese; {zh-sg} Singapore Chinese; {zh-mo} Macau Chinese; {zh-hk} Hong Kong Chinese; {zh-guoyu} Mandarin [Putonghua/Guoyu]; {zh-hakka} Hakka [formerly &quot;i-hakka&quot;]; {zh-min} Hokkien; {zh-min-nan} Southern Hokkien; {zh-wuu} Shanghaiese; {zh-xiang} Hunanese; {zh-gan} Gan; {zh-yue} Cantonese.</dd> 
<dt>{chn} : Chinook Jargon</dt> 
<dd>eq Chinook Wawa.</dd> 
<dt>{chp} : Chipewyan</dt> 
 
<dt>{cho} : Choctaw</dt> 
 
<dt>{cu} : Church Slavic</dt> 
<dd>eq Old Church Slavonic.</dd> 
<dt>{chk} : Chuukese</dt> 
<dd>eq Trukese. eq Chuuk. eq Truk. eq Ruk.</dd> 
<dt>{cv} : Chuvash</dt> 
 
<dt>{cop} : Coptic</dt> 
 
<dt>{kw} : Cornish</dt> 
 
<dt>{co} : Corsican</dt> 
<dd>eq Corse.</dd> 
<dt>{cr} : Cree</dt> 
<dd>NOT Creek! (Formerly &quot;cre&quot;.)</dd> 
<dt>{mus} : Creek</dt> 
<dd>NOT Cree!</dd> 
<dt>[{cpe} : English-based Creoles and pidgins (Other)]</dt> 
 
<dt>[{cpf} : French-based Creoles and pidgins (Other)]</dt> 
 
<dt>[{cpp} : Portuguese-based Creoles and pidgins (Other)]</dt> 
 
<dt>[{crp} : Creoles and pidgins (Other)]</dt> 
 
<dt>{hr} : Croatian</dt> 
<dd>eq Croat.</dd> 
<dt>[{cus} : Cushitic (Other)]</dt> 
 
<dt>{cs} : Czech</dt> 
 
<dt>{dak} : Dakota</dt> 
<dd>eq Nakota. eq Latoka.</dd> 
<dt>{da} : Danish</dt> 
 
<dt>{dar} : Dargwa</dt> 
 
<dt>{day} : Dayak</dt> 
 
<dt>{i-default} : Default (Fallthru) Language</dt> 
<dd>Defined in RFC 2277, this is for tagging text (which must include English text, and might/should include text in other appropriate languages) that is emitted in a context where language-negotiation wasn't possible -- in SMTP mail failure messages, for example.</dd> 
<dt>{del} : Delaware</dt> 
 
<dt>{din} : Dinka</dt> 
 
<dt>{dv} : Divehi</dt> 
<dd>eq Maldivian. (Formerly &quot;div&quot;.)</dd> 
<dt>{doi} : Dogri</dt> 
<dd>NOT Dogrib!</dd> 
<dt>{dgr} : Dogrib</dt> 
<dd>NOT Dogri!</dd> 
<dt>[{dra} : Dravidian (Other)]</dt> 
 
<dt>{dua} : Duala</dt> 
 
<dt>{nl} : Dutch</dt> 
<dd>eq Netherlander. Notable forms: {nl-nl} Netherlands Dutch; {nl-be} Belgian Dutch.</dd> 
<dt>{dum} : Middle Dutch (ca.1050-1350)</dt> 
<dd>(Historical)</dd> 
<dt>{dyu} : Dyula</dt> 
 
<dt>{dz} : Dzongkha</dt> 
 
<dt>{efi} : Efik</dt> 
 
<dt>{egy} : Ancient Egyptian</dt> 
<dd>(Historical)</dd> 
<dt>{eka} : Ekajuk</dt> 
 
<dt>{elx} : Elamite</dt> 
<dd>(Historical)</dd> 
<dt>{en} : English</dt> 
<dd>Notable forms: {en-au} Australian English; {en-bz} Belize English; {en-ca} Canadian English; {en-gb} UK English; {en-ie} Irish English; {en-jm} Jamaican English; {en-nz} New Zealand English; {en-ph} Philippine English; {en-tt} Trinidad English; {en-us} US English; {en-za} South African English; {en-zw} Zimbabwe English.</dd> 
<dt>{enm} : Old English (1100-1500)</dt> 
<dd>(Historical)</dd> 
<dt>{ang} : Old English (ca.450-1100)</dt> 
<dd>eq Anglo-Saxon. (Historical)</dd> 
<dt>{i-enochian} : Enochian (Artificial)</dt> 
 
<dt>{myv} : Erzya</dt> 
 
<dt>{eo} : Esperanto</dt> 
<dd>(Artificial)</dd> 
<dt>{et} : Estonian</dt> 
 
<dt>{ee} : Ewe</dt> 
<dd>(Formerly &quot;ewe&quot;.)</dd> 
<dt>{ewo} : Ewondo</dt> 
 
<dt>{fan} : Fang</dt> 
 
<dt>{fat} : Fanti</dt> 
 
<dt>{fo} : Faroese</dt> 
 
<dt>{fj} : Fijian</dt> 
 
<dt>{fi} : Finnish</dt> 
 
<dt>[{fiu} : Finno-Ugrian (Other)]</dt> 
<dd>eq Finno-Ugric. NOT Ugaritic!</dd> 
<dt>{fon} : Fon</dt> 
 
<dt>{fr} : French</dt> 
<dd>Notable forms: {fr-fr} France French; {fr-be} Belgian French; {fr-ca} Canadian French; {fr-ch} Swiss French; {fr-lu} Luxembourg French; {fr-mc} Monaco French.</dd> 
<dt>{frm} : Middle French (ca.1400-1600)</dt> 
<dd>(Historical)</dd> 
<dt>{fro} : Old French (842-ca.1400)</dt> 
<dd>(Historical)</dd> 
<dt>{fy} : Frisian</dt> 
 
<dt>{fur} : Friulian</dt> 
 
<dt>{ff} : Fulah</dt> 
<dd>(Formerly &quot;ful&quot;.)</dd> 
<dt>{gaa} : Ga</dt> 
 
<dt>{gd} : Scots Gaelic</dt> 
<dd>NOT Scots!</dd> 
<dt>{gl} : Gallegan</dt> 
<dd>eq Galician</dd> 
<dt>{lg} : Ganda</dt> 
<dd>(Formerly &quot;lug&quot;.)</dd> 
<dt>{gay} : Gayo</dt> 
 
<dt>{gba} : Gbaya</dt> 
 
<dt>{gez} : Geez</dt> 
<dd>eq Ge'ez</dd> 
<dt>{ka} : Georgian</dt> 
 
<dt>{de} : German</dt> 
<dd>Notable forms: {de-at} Austrian German; {de-be} Belgian German; {de-ch} Swiss German; {de-de} Germany German; {de-li} Liechtenstein German; {de-lu} Luxembourg German.</dd> 
<dt>{gmh} : Middle High German (ca.1050-1500)</dt> 
<dd>(Historical)</dd> 
<dt>{goh} : Old High German (ca.750-1050)</dt> 
<dd>(Historical)</dd> 
<dt>[{gem} : Germanic (Other)]</dt> 
 
<dt>{gil} : Gilbertese</dt> 
 
<dt>{gon} : Gondi</dt> 
 
<dt>{gor} : Gorontalo</dt> 
 
<dt>{got} : Gothic</dt> 
<dd>(Historical)</dd> 
<dt>{grb} : Grebo</dt> 
 
<dt>{grc} : Ancient Greek</dt> 
<dd>(Historical) (Until 15th century or so.)</dd> 
<dt>{el} : Modern Greek</dt> 
<dd>(Since 15th century or so.)</dd> 
<dt>{gn} : Guarani</dt> 
<dd>Guaraní</dd> 
<dt>{gu} : Gujarati</dt> 
 
<dt>{gwi} : Gwich'in</dt> 
<dd>eq Gwichin</dd> 
<dt>{hai} : Haida</dt> 
 
<dt>{ht} : Haitian</dt> 
<dd>eq Haitian Creole</dd> 
<dt>{ha} : Hausa</dt> 
 
<dt>{haw} : Hawaiian</dt> 
<dd>Hawai'ian</dd> 
<dt>{he} : Hebrew</dt> 
<dd>(Formerly &quot;iw&quot;.)</dd> 
<dt>{hz} : Herero</dt> 
 
<dt>{hil} : Hiligaynon</dt> 
 
<dt>{him} : Himachali</dt> 
 
<dt>{hi} : Hindi</dt> 
 
<dt>{ho} : Hiri Motu</dt> 
 
<dt>{hit} : Hittite</dt> 
<dd>(Historical)</dd> 
<dt>{hmn} : Hmong</dt> 
 
<dt>{hu} : Hungarian</dt> 
 
<dt>{hup} : Hupa</dt> 
 
<dt>{iba} : Iban</dt> 
 
<dt>{is} : Icelandic</dt> 
 
<dt>{io} : Ido</dt> 
<dd>(Artificial)</dd> 
<dt>{ig} : Igbo</dt> 
<dd>(Formerly &quot;ibo&quot;.)</dd> 
<dt>{ijo} : Ijo</dt> 
 
<dt>{ilo} : Iloko</dt> 
 
<dt>[{inc} : Indic (Other)]</dt> 
 
<dt>[{ine} : Indo-European (Other)]</dt> 
 
<dt>{id} : Indonesian</dt> 
<dd>(Formerly &quot;in&quot;.)</dd> 
<dt>{inh} : Ingush</dt> 
 
<dt>{ia} : Interlingua (International Auxiliary Language Association)</dt> 
<dd>(Artificial) NOT Interlingue!</dd> 
<dt>{ie} : Interlingue</dt> 
<dd>(Artificial) NOT Interlingua!</dd> 
<dt>{iu} : Inuktitut</dt> 
<dd>A subform of &quot;Eskimo&quot;.</dd> 
<dt>{ik} : Inupiaq</dt> 
<dd>A subform of &quot;Eskimo&quot;.</dd> 
<dt>[{ira} : Iranian (Other)]</dt> 
 
<dt>{ga} : Irish</dt> 
 
<dt>{mga} : Middle Irish (900-1200)</dt> 
<dd>(Historical)</dd> 
<dt>{sga} : Old Irish (to 900)</dt> 
<dd>(Historical)</dd> 
<dt>[{iro} : Iroquoian languages]</dt> 
 
<dt>{it} : Italian</dt> 
<dd>Notable forms: {it-it} Italy Italian; {it-ch} Swiss Italian.</dd> 
<dt>{ja} : Japanese</dt> 
<dd>(NOT &quot;jp&quot;!)</dd> 
<dt>{jv} : Javanese</dt> 
<dd>(Formerly &quot;jw&quot; because of a typo.)</dd> 
<dt>{jrb} : Judeo-Arabic</dt> 
 
<dt>{jpr} : Judeo-Persian</dt> 
 
<dt>{kbd} : Kabardian</dt> 
 
<dt>{kab} : Kabyle</dt> 
 
<dt>{kac} : Kachin</dt> 
 
<dt>{kl} : Kalaallisut</dt> 
<dd>eq Greenlandic &quot;Eskimo&quot;</dd> 
<dt>{xal} : Kalmyk</dt> 
 
<dt>{kam} : Kamba</dt> 
 
<dt>{kn} : Kannada</dt> 
<dd>eq Kanarese. NOT Canadian!</dd> 
<dt>{kr} : Kanuri</dt> 
<dd>(Formerly &quot;kau&quot;.)</dd> 
<dt>{krc} : Karachay-Balkar</dt> 
 
<dt>{kaa} : Kara-Kalpak</dt> 
 
<dt>{kar} : Karen</dt> 
 
<dt>{ks} : Kashmiri</dt> 
 
<dt>{csb} : Kashubian</dt> 
<dd>eq Kashub</dd> 
<dt>{kaw} : Kawi</dt> 
 
<dt>{kk} : Kazakh</dt> 
 
<dt>{kha} : Khasi</dt> 
 
<dt>{km} : Khmer</dt> 
<dd>eq Cambodian. eq Kampuchean.</dd> 
<dt>[{khi} : Khoisan (Other)]</dt> 
 
<dt>{kho} : Khotanese</dt> 
 
<dt>{ki} : Kikuyu</dt> 
<dd>eq Gikuyu.</dd> 
<dt>{kmb} : Kimbundu</dt> 
 
<dt>{rw} : Kinyarwanda</dt> 
 
<dt>{ky} : Kirghiz</dt> 
 
<dt>{i-klingon} : Klingon</dt> 
 
<dt>{kv} : Komi</dt> 
 
<dt>{kg} : Kongo</dt> 
<dd>(Formerly &quot;kon&quot;.)</dd> 
<dt>{kok} : Konkani</dt> 
 
<dt>{ko} : Korean</dt> 
 
<dt>{kos} : Kosraean</dt> 
 
<dt>{kpe} : Kpelle</dt> 
 
<dt>{kro} : Kru</dt> 
 
<dt>{kj} : Kuanyama</dt> 
 
<dt>{kum} : Kumyk</dt> 
 
<dt>{ku} : Kurdish</dt> 
 
<dt>{kru} : Kurukh</dt> 
 
<dt>{kut} : Kutenai</dt> 
 
<dt>{lad} : Ladino</dt> 
<dd>eq Judeo-Spanish. NOT Ladin (a minority language in Italy).</dd> 
<dt>{lah} : Lahnda</dt> 
<dd>NOT Lamba!</dd> 
<dt>{lam} : Lamba</dt> 
<dd>NOT Lahnda!</dd> 
<dt>{lo} : Lao</dt> 
<dd>eq Laotian.</dd> 
<dt>{la} : Latin</dt> 
<dd>(Historical) NOT Ladin! NOT Ladino!</dd> 
<dt>{lv} : Latvian</dt> 
<dd>eq Lettish.</dd> 
<dt>{lb} : Letzeburgesch</dt> 
<dd>eq Luxemburgian, eq Luxemburger. (Formerly &quot;i-lux&quot;.)</dd> 
<dt>{lez} : Lezghian</dt> 
 
<dt>{li} : Limburgish</dt> 
<dd>eq Limburger, eq Limburgan. NOT Letzeburgesch!</dd> 
<dt>{ln} : Lingala</dt> 
 
<dt>{lt} : Lithuanian</dt> 
 
<dt>{nds} : Low German</dt> 
<dd>eq Low Saxon. eq Low German. eq Low Saxon.</dd> 
<dt>{art-lojban} : Lojban (Artificial)</dt> 
 
<dt>{loz} : Lozi</dt> 
 
<dt>{lu} : Luba-Katanga</dt> 
<dd>(Formerly &quot;lub&quot;.)</dd> 
<dt>{lua} : Luba-Lulua</dt> 
 
<dt>{lui} : Luiseno</dt> 
<dd>eq Luiseño.</dd> 
<dt>{lun} : Lunda</dt> 
 
<dt>{luo} : Luo (Kenya and Tanzania)</dt> 
 
<dt>{lus} : Lushai</dt> 
 
<dt>{mk} : Macedonian</dt> 
<dd>eq the modern Slavic language spoken in what was Yugoslavia. NOT the form of Greek spoken in Greek Macedonia!</dd> 
<dt>{mad} : Madurese</dt> 
 
<dt>{mag} : Magahi</dt> 
 
<dt>{mai} : Maithili</dt> 
 
<dt>{mak} : Makasar</dt> 
 
<dt>{mg} : Malagasy</dt> 
 
<dt>{ms} : Malay</dt> 
<dd>NOT Malayalam!</dd> 
<dt>{ml} : Malayalam</dt> 
<dd>NOT Malay!</dd> 
<dt>{mt} : Maltese</dt> 
 
<dt>{mnc} : Manchu</dt> 
 
<dt>{mdr} : Mandar</dt> 
<dd>NOT Mandarin!</dd> 
<dt>{man} : Mandingo</dt> 
 
<dt>{mni} : Manipuri</dt> 
<dd>eq Meithei.</dd> 
<dt>[{mno} : Manobo languages]</dt> 
 
<dt>{gv} : Manx</dt> 
 
<dt>{mi} : Maori</dt> 
<dd>NOT Mari!</dd> 
<dt>{mr} : Marathi</dt> 
 
<dt>{chm} : Mari</dt> 
<dd>NOT Maori!</dd> 
<dt>{mh} : Marshall</dt> 
<dd>eq Marshallese.</dd> 
<dt>{mwr} : Marwari</dt> 
 
<dt>{mas} : Masai</dt> 
 
<dt>[{myn} : Mayan languages]</dt> 
 
<dt>{men} : Mende</dt> 
 
<dt>{mic} : Micmac</dt> 
 
<dt>{min} : Minangkabau</dt> 
 
<dt>{i-mingo} : Mingo</dt> 
<dd>eq the Irquoian language West Virginia Seneca. NOT New York Seneca!</dd> 
<dt>[{mis} : Miscellaneous languages]</dt> 
<dd>Don't use this.</dd> 
<dt>{moh} : Mohawk</dt> 
 
<dt>{mdf} : Moksha</dt> 
 
<dt>{mo} : Moldavian</dt> 
<dd>eq Moldovan.</dd> 
<dt>[{mkh} : Mon-Khmer (Other)]</dt> 
 
<dt>{lol} : Mongo</dt> 
 
<dt>{mn} : Mongolian</dt> 
<dd>eq Mongol.</dd> 
<dt>{mos} : Mossi</dt> 
 
<dt>[{mul} : Multiple languages]</dt> 
<dd>Not for normal use.</dd> 
<dt>[{mun} : Munda languages]</dt> 
 
<dt>{nah} : Nahuatl</dt> 
 
<dt>{nap} : Neapolitan</dt> 
 
<dt>{na} : Nauru</dt> 
 
<dt>{nv} : Navajo</dt> 
<dd>eq Navaho. (Formerly &quot;i-navajo&quot;.)</dd> 
<dt>{nd} : North Ndebele</dt> 
 
<dt>{nr} : South Ndebele</dt> 
 
<dt>{ng} : Ndonga</dt> 
 
<dt>{ne} : Nepali</dt> 
<dd>eq Nepalese. Notable forms: {ne-np} Nepal Nepali; {ne-in} India Nepali.</dd> 
<dt>{new} : Newari</dt> 
 
<dt>{nia} : Nias</dt> 
 
<dt>[{nic} : Niger-Kordofanian (Other)]</dt> 
 
<dt>[{ssa} : Nilo-Saharan (Other)]</dt> 
 
<dt>{niu} : Niuean</dt> 
 
<dt>{nog} : Nogai</dt> 
 
<dt>{non} : Old Norse</dt> 
<dd>(Historical)</dd> 
<dt>[{nai} : North American Indian]</dt> 
<dd>Do not use this.</dd> 
<dt>{no} : Norwegian</dt> 
<dd>Note the two following forms:</dd> 
<dt>{nb} : Norwegian Bokmal</dt> 
<dd>eq Bokmål, (A form of Norwegian.) (Formerly &quot;no-bok&quot;.)</dd> 
<dt>{nn} : Norwegian Nynorsk</dt> 
<dd>(A form of Norwegian.) (Formerly &quot;no-nyn&quot;.)</dd> 
<dt>[{nub} : Nubian languages]</dt> 
 
<dt>{nym} : Nyamwezi</dt> 
 
<dt>{nyn} : Nyankole</dt> 
 
<dt>{nyo} : Nyoro</dt> 
 
<dt>{nzi} : Nzima</dt> 
 
<dt>{oc} : Occitan (post 1500)</dt> 
<dd>eq Provençal, eq Provencal</dd> 
<dt>{oj} : Ojibwa</dt> 
<dd>eq Ojibwe. (Formerly &quot;oji&quot;.)</dd> 
<dt>{or} : Oriya</dt> 
 
<dt>{om} : Oromo</dt> 
 
<dt>{osa} : Osage</dt> 
 
<dt>{os} : Ossetian; Ossetic</dt> 
 
<dt>[{oto} : Otomian languages]</dt> 
<dd>Group of languages collectively called &quot;Otomí&quot;.</dd> 
<dt>{pal} : Pahlavi</dt> 
<dd>eq Pahlevi</dd> 
<dt>{i-pwn} : Paiwan</dt> 
<dd>eq Pariwan</dd> 
<dt>{pau} : Palauan</dt> 
 
<dt>{pi} : Pali</dt> 
<dd>(Historical?)</dd> 
<dt>{pam} : Pampanga</dt> 
 
<dt>{pag} : Pangasinan</dt> 
 
<dt>{pa} : Panjabi</dt> 
<dd>eq Punjabi</dd> 
<dt>{pap} : Papiamento</dt> 
<dd>eq Papiamentu.</dd> 
<dt>[{paa} : Papuan (Other)]</dt> 
 
<dt>{fa} : Persian</dt> 
<dd>eq Farsi. eq Iranian.</dd> 
<dt>{peo} : Old Persian (ca.600-400 B.C.)</dt> 
 
<dt>[{phi} : Philippine (Other)]</dt> 
 
<dt>{phn} : Phoenician</dt> 
<dd>(Historical)</dd> 
<dt>{pon} : Pohnpeian</dt> 
<dd>NOT Pompeiian!</dd> 
<dt>{pl} : Polish</dt> 
 
<dt>{pt} : Portuguese</dt> 
<dd>eq Portugese. Notable forms: {pt-pt} Portugal Portuguese; {pt-br} Brazilian Portuguese.</dd> 
<dt>[{pra} : Prakrit languages]</dt> 
 
<dt>{pro} : Old Provencal (to 1500)</dt> 
<dd>eq Old Provençal. (Historical.)</dd> 
<dt>{ps} : Pushto</dt> 
<dd>eq Pashto. eq Pushtu.</dd> 
<dt>{qu} : Quechua</dt> 
<dd>eq Quecha.</dd> 
<dt>{rm} : Raeto-Romance</dt> 
<dd>eq Romansh.</dd> 
<dt>{raj} : Rajasthani</dt> 
 
<dt>{rap} : Rapanui</dt> 
 
<dt>{rar} : Rarotongan</dt> 
 
<dt>[{qaa - qtz} : Reserved for local use.]</dt> 
 
<dt>[{roa} : Romance (Other)]</dt> 
<dd>NOT Romanian! NOT Romany! NOT Romansh!</dd> 
<dt>{ro} : Romanian</dt> 
<dd>eq Rumanian. NOT Romany!</dd> 
<dt>{rom} : Romany</dt> 
<dd>eq Rom. NOT Romanian!</dd> 
<dt>{rn} : Rundi</dt> 
 
<dt>{ru} : Russian</dt> 
<dd>NOT White Russian! NOT Rusyn!</dd> 
<dt>[{sal} : Salishan languages]</dt> 
<dd>Large language group.</dd> 
<dt>{sam} : Samaritan Aramaic</dt> 
<dd>NOT Aramaic!</dd> 
<dt>{se} : Northern Sami</dt> 
<dd>eq Lappish. eq Lapp. eq (Northern) Saami.</dd> 
<dt>{sma} : Southern Sami</dt> 
 
<dt>{smn} : Inari Sami</dt> 
 
<dt>{smj} : Lule Sami</dt> 
 
<dt>{sms} : Skolt Sami</dt> 
 
<dt>[{smi} : Sami languages (Other)]</dt> 
 
<dt>{sm} : Samoan</dt> 
 
<dt>{sad} : Sandawe</dt> 
 
<dt>{sg} : Sango</dt> 
 
<dt>{sa} : Sanskrit</dt> 
<dd>(Historical)</dd> 
<dt>{sat} : Santali</dt> 
 
<dt>{sc} : Sardinian</dt> 
<dd>eq Sard.</dd> 
<dt>{sas} : Sasak</dt> 
 
<dt>{sco} : Scots</dt> 
<dd>NOT Scots Gaelic!</dd> 
<dt>{sel} : Selkup</dt> 
 
<dt>[{sem} : Semitic (Other)]</dt> 
 
<dt>{sr} : Serbian</dt> 
<dd>eq Serb. NOT Sorbian. <p>Notable forms: {sr-cyrl} : Serbian in Cyrillic script; {sr-latn} : Serbian in Latin script.</p> </dd> 
<dt>{srr} : Serer</dt> 
 
<dt>{shn} : Shan</dt> 
 
<dt>{sn} : Shona</dt> 
 
<dt>{sid} : Sidamo</dt> 
 
<dt>{sgn-...} : Sign Languages</dt> 
<dd>Always use with a subtag. Notable forms: {sgn-gb} British Sign Language (BSL); {sgn-ie} Irish Sign Language (ESL); {sgn-ni} Nicaraguan Sign Language (ISN); {sgn-us} American Sign Language (ASL). <p>(And so on with other country codes as the subtag.)</p> </dd> 
<dt>{bla} : Siksika</dt> 
<dd>eq Blackfoot. eq Pikanii.</dd> 
<dt>{sd} : Sindhi</dt> 
 
<dt>{si} : Sinhalese</dt> 
<dd>eq Sinhala.</dd> 
<dt>[{sit} : Sino-Tibetan (Other)]</dt> 
 
<dt>[{sio} : Siouan languages]</dt> 
 
<dt>{den} : Slave (Athapascan)</dt> 
<dd>(&quot;Slavey&quot; is a subform.)</dd> 
<dt>[{sla} : Slavic (Other)]</dt> 
 
<dt>{sk} : Slovak</dt> 
<dd>eq Slovakian.</dd> 
<dt>{sl} : Slovenian</dt> 
<dd>eq Slovene.</dd> 
<dt>{sog} : Sogdian</dt> 
 
<dt>{so} : Somali</dt> 
 
<dt>{son} : Songhai</dt> 
 
<dt>{snk} : Soninke</dt> 
 
<dt>{wen} : Sorbian languages</dt> 
<dd>eq Wendish. eq Sorb. eq Lusatian. eq Wend. NOT Venda! NOT Serbian!</dd> 
<dt>{nso} : Northern Sotho</dt> 
 
<dt>{st} : Southern Sotho</dt> 
<dd>eq Sutu. eq Sesotho.</dd> 
<dt>[{sai} : South American Indian (Other)]</dt> 
 
<dt>{es} : Spanish</dt> 
<dd>Notable forms: {es-ar} Argentine Spanish; {es-bo} Bolivian Spanish; {es-cl} Chilean Spanish; {es-co} Colombian Spanish; {es-do} Dominican Spanish; {es-ec} Ecuadorian Spanish; {es-es} Spain Spanish; {es-gt} Guatemalan Spanish; {es-hn} Honduran Spanish; {es-mx} Mexican Spanish; {es-pa} Panamanian Spanish; {es-pe} Peruvian Spanish; {es-pr} Puerto Rican Spanish; {es-py} Paraguay Spanish; {es-sv} Salvadoran Spanish; {es-us} US Spanish; {es-uy} Uruguayan Spanish; {es-ve} Venezuelan Spanish.</dd> 
<dt>{suk} : Sukuma</dt> 
 
<dt>{sux} : Sumerian</dt> 
<dd>(Historical)</dd> 
<dt>{su} : Sundanese</dt> 
 
<dt>{sus} : Susu</dt> 
 
<dt>{sw} : Swahili</dt> 
<dd>eq Kiswahili</dd> 
<dt>{ss} : Swati</dt> 
 
<dt>{sv} : Swedish</dt> 
<dd>Notable forms: {sv-se} Sweden Swedish; {sv-fi} Finland Swedish.</dd> 
<dt>{syr} : Syriac</dt> 
 
<dt>{tl} : Tagalog</dt> 
 
<dt>{ty} : Tahitian</dt> 
 
<dt>[{tai} : Tai (Other)]</dt> 
<dd>NOT Thai!</dd> 
<dt>{tg} : Tajik</dt> 
 
<dt>{tmh} : Tamashek</dt> 
 
<dt>{ta} : Tamil</dt> 
 
<dt>{i-tao} : Tao</dt> 
<dd>eq Yami.</dd> 
<dt>{tt} : Tatar</dt> 
 
<dt>{i-tay} : Tayal</dt> 
<dd>eq Atayal. eq Atayan.</dd> 
<dt>{te} : Telugu</dt> 
 
<dt>{ter} : Tereno</dt> 
 
<dt>{tet} : Tetum</dt> 
 
<dt>{th} : Thai</dt> 
<dd>NOT Tai!</dd> 
<dt>{bo} : Tibetan</dt> 
 
<dt>{tig} : Tigre</dt> 
 
<dt>{ti} : Tigrinya</dt> 
 
<dt>{tem} : Timne</dt> 
<dd>eq Themne. eq Timene.</dd> 
<dt>{tiv} : Tiv</dt> 
 
<dt>{tli} : Tlingit</dt> 
 
<dt>{tpi} : Tok Pisin</dt> 
 
<dt>{tkl} : Tokelau</dt> 
 
<dt>{tog} : Tonga (Nyasa)</dt> 
<dd>NOT Tsonga!</dd> 
<dt>{to} : Tonga (Tonga Islands)</dt> 
<dd>(Pronounced &quot;Tong-a&quot;, not &quot;Tong-ga&quot;) <p>NOT Tsonga!</p> </dd> 
<dt>{tsi} : Tsimshian</dt> 
<dd>eq Sm'algyax</dd> 
<dt>{ts} : Tsonga</dt> 
<dd>NOT Tonga!</dd> 
<dt>{i-tsu} : Tsou</dt> 
 
<dt>{tn} : Tswana</dt> 
<dd>Same as Setswana.</dd> 
<dt>{tum} : Tumbuka</dt> 
 
<dt>[{tup} : Tupi languages]</dt> 
 
<dt>{tr} : Turkish</dt> 
<dd>(Typically in Roman script)</dd> 
<dt>{ota} : Ottoman Turkish (1500-1928)</dt> 
<dd>(Typically in Arabic script) (Historical)</dd> 
<dt>{crh} : Crimean Turkish</dt> 
<dd>eq Crimean Tatar</dd> 
<dt>{tk} : Turkmen</dt> 
<dd>eq Turkmeni.</dd> 
<dt>{tvl} : Tuvalu</dt> 
 
<dt>{tyv} : Tuvinian</dt> 
<dd>eq Tuvan. eq Tuvin.</dd> 
<dt>{tw} : Twi</dt> 
 
<dt>{udm} : Udmurt</dt> 
 
<dt>{uga} : Ugaritic</dt> 
<dd>NOT Ugric!</dd> 
<dt>{ug} : Uighur</dt> 
 
<dt>{uk} : Ukrainian</dt> 
 
<dt>{umb} : Umbundu</dt> 
 
<dt>{und} : Undetermined</dt> 
<dd>Not a tag for normal use.</dd> 
<dt>{ur} : Urdu</dt> 
 
<dt>{uz} : Uzbek</dt> 
<dd>eq Özbek <p>Notable forms: {uz-cyrl} Uzbek in Cyrillic script; {uz-latn} Uzbek in Latin script.</p> </dd> 
<dt>{vai} : Vai</dt> 
 
<dt>{ve} : Venda</dt> 
<dd>NOT Wendish! NOT Wend! NOT Avestan! (Formerly &quot;ven&quot;.)</dd> 
<dt>{vi} : Vietnamese</dt> 
<dd>eq Viet.</dd> 
<dt>{vo} : Volapuk</dt> 
<dd>eq Volapük. (Artificial)</dd> 
<dt>{vot} : Votic</dt> 
<dd>eq Votian. eq Vod.</dd> 
<dt>[{wak} : Wakashan languages]</dt> 
 
<dt>{wa} : Walloon</dt> 
 
<dt>{wal} : Walamo</dt> 
<dd>eq Wolaytta.</dd> 
<dt>{war} : Waray</dt> 
<dd>Presumably the Philippine language Waray-Waray (Samareño), not the smaller Philippine language Waray Sorsogon, nor the extinct Australian language Waray.</dd> 
<dt>{was} : Washo</dt> 
<dd>eq Washoe</dd> 
<dt>{cy} : Welsh</dt> 
 
<dt>{wo} : Wolof</dt> 
 
<dt>{x-...} : Unregistered (Semi-Private Use)</dt> 
<dd>&quot;x-&quot; is a prefix for language tags that are not registered with ISO or IANA. Example, x-double-dutch</dd> 
<dt>{xh} : Xhosa</dt> 
 
<dt>{sah} : Yakut</dt> 
 
<dt>{yao} : Yao</dt> 
<dd>(The Yao in Malawi?)</dd> 
<dt>{yap} : Yapese</dt> 
<dd>eq Yap</dd> 
<dt>{ii} : Sichuan Yi</dt> 
 
<dt>{yi} : Yiddish</dt> 
<dd>Formerly &quot;ji&quot;. Usually in Hebrew script. <p>Notable forms: {yi-latn} Yiddish in Latin script</p> </dd> 
<dt>{yo} : Yoruba</dt> 
 
<dt>[{ypk} : Yupik languages]</dt> 
<dd>Several &quot;Eskimo&quot; languages.</dd> 
<dt>{znd} : Zande</dt> 
 
<dt>[{zap} : Zapotec]</dt> 
<dd>(A group of languages.)</dd> 
<dt>{zen} : Zenaga</dt> 
<dd>NOT Zend.</dd> 
<dt>{za} : Zhuang</dt> 
 
<dt>{zu} : Zulu</dt> 
 
<dt>{zun} : Zuni</dt> 
<dd>eq Zuñi</dd>
</dl> <h2>SEE ALSO</h2>
<p>I18N::LangTags and its &quot;See Also&quot; section.</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright (c) 2001+ Sean M. Burke. All rights reserved.</p>
<p>You can redistribute and/or modify this document under the same terms as Perl itself.</p>
<p>This document is provided in the hope that it will be useful, but without any warranty; without even the implied warranty of accuracy, authoritativeness, completeness, merchantability, or fitness for a particular purpose.</p>
<p>Email any corrections or questions to me.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke, sburke@cpan.org</p>
