---
title: "Pango::Language(3)"
name: "pango-language"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-language/"
description: "Pango::Language – an object that represents a language tag"
---

<p>Pango::Language – an object that represents a language tag</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::Language
</pre> <h2>METHODS</h2> <h3>language = Pango::Language-&gt;<b>get_default</b></h3>
<p>Since: pango 1.16</p> <h3>direction = Pango-&gt;<b>find_base_dir</b> ($text)</h3>
<dl> 
<dt>•</dt> 
<dd>$text (string)</dd>
</dl>
<p>Since: pango 1.4</p> <h3>language = Pango::Language-&gt;<b>from_string</b> ($language)</h3>
<dl> 
<dt>•</dt> 
<dd>$language (string)</dd>
</dl> <h3>boolean = $language-&gt;<b>includes_script</b> ($script)</h3>
<dl> 
<dt>•</dt> 
<dd>$script (Pango::Script)</dd>
</dl>
<p>Since: pango 1.4</p> <h3>boolean = $language-&gt;<b>matches</b> ($range_list)</h3>
<dl> 
<dt>•</dt> 
<dd>$range_list (string)</dd>
</dl> <h3>string = $language-&gt;<b>to_string</b></h3> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Direction</h3>
<ul> <li>'ltr' / 'PANGO_DIRECTION_LTR'</li> <li>'rtl' / 'PANGO_DIRECTION_RTL'</li> <li>'ttb-ltr' / 'PANGO_DIRECTION_TTB_LTR'</li> <li>'ttb-rtl' / 'PANGO_DIRECTION_TTB_RTL'</li> <li>'weak-ltr' / 'PANGO_DIRECTION_WEAK_LTR'</li> <li>'weak-rtl' / 'PANGO_DIRECTION_WEAK_RTL'</li> <li>'neutral' / 'PANGO_DIRECTION_NEUTRAL'</li>
</ul> <h3>enum Pango::Script</h3>
<ul> <li>'invalid-code' / 'PANGO_SCRIPT_INVALID_CODE'</li> <li>'common' / 'PANGO_SCRIPT_COMMON'</li> <li>'inherited' / 'PANGO_SCRIPT_INHERITED'</li> <li>'arabic' / 'PANGO_SCRIPT_ARABIC'</li> <li>'armenian' / 'PANGO_SCRIPT_ARMENIAN'</li> <li>'bengali' / 'PANGO_SCRIPT_BENGALI'</li> <li>'bopomofo' / 'PANGO_SCRIPT_BOPOMOFO'</li> <li>'cherokee' / 'PANGO_SCRIPT_CHEROKEE'</li> <li>'coptic' / 'PANGO_SCRIPT_COPTIC'</li> <li>'cyrillic' / 'PANGO_SCRIPT_CYRILLIC'</li> <li>'deseret' / 'PANGO_SCRIPT_DESERET'</li> <li>'devanagari' / 'PANGO_SCRIPT_DEVANAGARI'</li> <li>'ethiopic' / 'PANGO_SCRIPT_ETHIOPIC'</li> <li>'georgian' / 'PANGO_SCRIPT_GEORGIAN'</li> <li>'gothic' / 'PANGO_SCRIPT_GOTHIC'</li> <li>'greek' / 'PANGO_SCRIPT_GREEK'</li> <li>'gujarati' / 'PANGO_SCRIPT_GUJARATI'</li> <li>'gurmukhi' / 'PANGO_SCRIPT_GURMUKHI'</li> <li>'han' / 'PANGO_SCRIPT_HAN'</li> <li>'hangul' / 'PANGO_SCRIPT_HANGUL'</li> <li>'hebrew' / 'PANGO_SCRIPT_HEBREW'</li> <li>'hiragana' / 'PANGO_SCRIPT_HIRAGANA'</li> <li>'kannada' / 'PANGO_SCRIPT_KANNADA'</li> <li>'katakana' / 'PANGO_SCRIPT_KATAKANA'</li> <li>'khmer' / 'PANGO_SCRIPT_KHMER'</li> <li>'lao' / 'PANGO_SCRIPT_LAO'</li> <li>'latin' / 'PANGO_SCRIPT_LATIN'</li> <li>'malayalam' / 'PANGO_SCRIPT_MALAYALAM'</li> <li>'mongolian' / 'PANGO_SCRIPT_MONGOLIAN'</li> <li>'myanmar' / 'PANGO_SCRIPT_MYANMAR'</li> <li>'ogham' / 'PANGO_SCRIPT_OGHAM'</li> <li>'old-italic' / 'PANGO_SCRIPT_OLD_ITALIC'</li> <li>'oriya' / 'PANGO_SCRIPT_ORIYA'</li> <li>'runic' / 'PANGO_SCRIPT_RUNIC'</li> <li>'sinhala' / 'PANGO_SCRIPT_SINHALA'</li> <li>'syriac' / 'PANGO_SCRIPT_SYRIAC'</li> <li>'tamil' / 'PANGO_SCRIPT_TAMIL'</li> <li>'telugu' / 'PANGO_SCRIPT_TELUGU'</li> <li>'thaana' / 'PANGO_SCRIPT_THAANA'</li> <li>'thai' / 'PANGO_SCRIPT_THAI'</li> <li>'tibetan' / 'PANGO_SCRIPT_TIBETAN'</li> <li>'canadian-aboriginal' / 'PANGO_SCRIPT_CANADIAN_ABORIGINAL'</li> <li>'yi' / 'PANGO_SCRIPT_YI'</li> <li>'tagalog' / 'PANGO_SCRIPT_TAGALOG'</li> <li>'hanunoo' / 'PANGO_SCRIPT_HANUNOO'</li> <li>'buhid' / 'PANGO_SCRIPT_BUHID'</li> <li>'tagbanwa' / 'PANGO_SCRIPT_TAGBANWA'</li> <li>'braille' / 'PANGO_SCRIPT_BRAILLE'</li> <li>'cypriot' / 'PANGO_SCRIPT_CYPRIOT'</li> <li>'limbu' / 'PANGO_SCRIPT_LIMBU'</li> <li>'osmanya' / 'PANGO_SCRIPT_OSMANYA'</li> <li>'shavian' / 'PANGO_SCRIPT_SHAVIAN'</li> <li>'linear-b' / 'PANGO_SCRIPT_LINEAR_B'</li> <li>'tai-le' / 'PANGO_SCRIPT_TAI_LE'</li> <li>'ugaritic' / 'PANGO_SCRIPT_UGARITIC'</li> <li>'new-tai-lue' / 'PANGO_SCRIPT_NEW_TAI_LUE'</li> <li>'buginese' / 'PANGO_SCRIPT_BUGINESE'</li> <li>'glagolitic' / 'PANGO_SCRIPT_GLAGOLITIC'</li> <li>'tifinagh' / 'PANGO_SCRIPT_TIFINAGH'</li> <li>'syloti-nagri' / 'PANGO_SCRIPT_SYLOTI_NAGRI'</li> <li>'old-persian' / 'PANGO_SCRIPT_OLD_PERSIAN'</li> <li>'kharoshthi' / 'PANGO_SCRIPT_KHAROSHTHI'</li> <li>'unknown' / 'PANGO_SCRIPT_UNKNOWN'</li> <li>'balinese' / 'PANGO_SCRIPT_BALINESE'</li> <li>'cuneiform' / 'PANGO_SCRIPT_CUNEIFORM'</li> <li>'phoenician' / 'PANGO_SCRIPT_PHOENICIAN'</li> <li>'phags-pa' / 'PANGO_SCRIPT_PHAGS_PA'</li> <li>'nko' / 'PANGO_SCRIPT_NKO'</li> <li>'kayah-li' / 'PANGO_SCRIPT_KAYAH_LI'</li> <li>'lepcha' / 'PANGO_SCRIPT_LEPCHA'</li> <li>'rejang' / 'PANGO_SCRIPT_REJANG'</li> <li>'sundanese' / 'PANGO_SCRIPT_SUNDANESE'</li> <li>'saurashtra' / 'PANGO_SCRIPT_SAURASHTRA'</li> <li>'cham' / 'PANGO_SCRIPT_CHAM'</li> <li>'ol-chiki' / 'PANGO_SCRIPT_OL_CHIKI'</li> <li>'vai' / 'PANGO_SCRIPT_VAI'</li> <li>'carian' / 'PANGO_SCRIPT_CARIAN'</li> <li>'lycian' / 'PANGO_SCRIPT_LYCIAN'</li> <li>'lydian' / 'PANGO_SCRIPT_LYDIAN'</li> <li>'batak' / 'PANGO_SCRIPT_BATAK'</li> <li>'brahmi' / 'PANGO_SCRIPT_BRAHMI'</li> <li>'mandaic' / 'PANGO_SCRIPT_MANDAIC'</li> <li>'chakma' / 'PANGO_SCRIPT_CHAKMA'</li> <li>'meroitic-cursive' / 'PANGO_SCRIPT_MEROITIC_CURSIVE'</li> <li>'meroitic-hieroglyphs' / 'PANGO_SCRIPT_MEROITIC_HIEROGLYPHS'</li> <li>'miao' / 'PANGO_SCRIPT_MIAO'</li> <li>'sharada' / 'PANGO_SCRIPT_SHARADA'</li> <li>'sora-sompeng' / 'PANGO_SCRIPT_SORA_SOMPENG'</li> <li>'takri' / 'PANGO_SCRIPT_TAKRI'</li> <li>'bassa-vah' / 'PANGO_SCRIPT_BASSA_VAH'</li> <li>'caucasian-albanian' / 'PANGO_SCRIPT_CAUCASIAN_ALBANIAN'</li> <li>'duployan' / 'PANGO_SCRIPT_DUPLOYAN'</li> <li>'elbasan' / 'PANGO_SCRIPT_ELBASAN'</li> <li>'grantha' / 'PANGO_SCRIPT_GRANTHA'</li> <li>'khojki' / 'PANGO_SCRIPT_KHOJKI'</li> <li>'khudawadi' / 'PANGO_SCRIPT_KHUDAWADI'</li> <li>'linear-a' / 'PANGO_SCRIPT_LINEAR_A'</li> <li>'mahajani' / 'PANGO_SCRIPT_MAHAJANI'</li> <li>'manichaean' / 'PANGO_SCRIPT_MANICHAEAN'</li> <li>'mende-kikakui' / 'PANGO_SCRIPT_MENDE_KIKAKUI'</li> <li>'modi' / 'PANGO_SCRIPT_MODI'</li> <li>'mro' / 'PANGO_SCRIPT_MRO'</li> <li>'nabataean' / 'PANGO_SCRIPT_NABATAEAN'</li> <li>'old-north-arabian' / 'PANGO_SCRIPT_OLD_NORTH_ARABIAN'</li> <li>'old-permic' / 'PANGO_SCRIPT_OLD_PERMIC'</li> <li>'pahawh-hmong' / 'PANGO_SCRIPT_PAHAWH_HMONG'</li> <li>'palmyrene' / 'PANGO_SCRIPT_PALMYRENE'</li> <li>'pau-cin-hau' / 'PANGO_SCRIPT_PAU_CIN_HAU'</li> <li>'psalter-pahlavi' / 'PANGO_SCRIPT_PSALTER_PAHLAVI'</li> <li>'siddham' / 'PANGO_SCRIPT_SIDDHAM'</li> <li>'tirhuta' / 'PANGO_SCRIPT_TIRHUTA'</li> <li>'warang-citi' / 'PANGO_SCRIPT_WARANG_CITI'</li> <li>'ahom' / 'PANGO_SCRIPT_AHOM'</li> <li>'anatolian-hieroglyphs' / 'PANGO_SCRIPT_ANATOLIAN_HIEROGLYPHS'</li> <li>'hatran' / 'PANGO_SCRIPT_HATRAN'</li> <li>'multani' / 'PANGO_SCRIPT_MULTANI'</li> <li>'old-hungarian' / 'PANGO_SCRIPT_OLD_HUNGARIAN'</li> <li>'signwriting' / 'PANGO_SCRIPT_SIGNWRITING'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>
