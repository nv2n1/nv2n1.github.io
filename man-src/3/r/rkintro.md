---
title: "RkIntro(3)"
name: "rkintro"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rkintro/"
description: "DICLib_intro – dictionary access library introduction"
---

<p><b><i>DICLib_intro</i></b> - dictionary access library introduction</p> <h2>DESCRIPTION</h2>
<p>The dictionary access library provides basic functions for kana-kanji conversion. The following files are prerequisite to using the dictionary access library:</p>
<dl> 
<dt>Header file</dt> 
<dd><b><i>canna/RK.h</i></b> <br/> An include file that contains data and function declarations for use by the kana-kanji conversion library. Include this file at compile time.</dd> 
<dt>Libraries</dt> 
<dd><b><i>libcanna.a, libcanna.so</i></b> <br/> Kana-kanji conversion libraries. Specify &quot;<b><i>-lcanna</i></b>&quot; at link time.</dd>
</dl> <h2>SUMMARY</h2>
<p>The dictionary access library provides three major categories of functions:</p>
<dl> 
<dt>¡¦</dt> 
<dd>Code conversion functions</dd>
</dl> <p>Convert character string codes between double-width and single-width characters and between hiragana and katakana. External data and initialization procedures are not required.</p> <dl> 
<dt>¡¦</dt> 
<dd>Romaji-kana conversion functions</dd>
</dl> <p>Convert Romaji to kana by using a Romaji-kana conversion table that defines the correspondence between Romaji and kana. The rules of Romaji-kana conversion can be altered by making modifications to this table.</p> <dl> 
<dt>¡¦</dt> 
<dd>Kana-kanji conversion functions</dd>
</dl> <p>Convert kana to kanji through continuous clause conversion by using a kana-kanji conversion dictionary that defines the correspondence between readings and words. Kana-kanji conversion can be performed to meet specific applications by making modifications to this dictionary.</p> <p>Among all the functions of Japanese input processing, this library performs only data conversion. To be able to enter Japanese text from a keyboard, therefore, it is necessary for users to write a keyboard handling routine within the application program.</p>
<dl> 
<dt>¡¦</dt> 
<dd>Code conversion functions</dd>
</dl> <dl> 
<dt><b><i>Rk(w)CvtZen</i></b></dt> 
<dd>Convert ASCII characters and single-width katakana to double-width characters.</dd> 
<dt><b><i>RkCvtHan</i></b></dt> 
<dd>Convert double-width symbols, alphanumeric characters, hiragana, and katakana to single-width characters.</dd> 
<dt><b><i>RkCvtKana</i></b></dt> 
<dd>Convert double-width hiragana to double-width katakana.</dd> 
<dt><b><i>RkCvtHira</i></b></dt> 
<dd>Convert double-width katakana to double-width hiragana.</dd> 
<dt><b><i>RkCvtEuc</i></b></dt> 
<dd>Convert shift JIS code to EUC code.</dd>
</dl> <dl> 
<dt>¡¦</dt> 
<dd>Romaji-kana conversion functions</dd>
</dl> <dl> 
<dt><b><i>RkOpenRoma</i></b></dt> 
<dd>Open the dictionary to use for Romaji-kana conversion.</dd> 
<dt><b><i>RkCloseRoma</i></b></dt> 
<dd>Close the dictionary used for Romaji-kana conversion.</dd> 
<dt><b><i>RkMapRoma</i></b></dt> 
<dd>Perform Romaji-kana conversion by using a specified Romaji-kana conversion dictionary.</dd> 
<dt><b><i>RkCvtRoma</i></b></dt> 
<dd>Convert an entire character string from Romaji to kana by iteratively using <b><i>RkMapRoma</i></b>.</dd>
</dl> <dl> 
<dt>¡¦</dt> 
<dd>Kana-kanji conversion functions</dd>
</dl> <dl> 
<dt><b><i>RkInitialize</i></b></dt> 
<dd>Initialize the kana-kanji conversion functions.</dd> 
<dt><b><i>RkFinalize</i></b></dt> 
<dd>Terminate the kana-kanji conversion functions.</dd> 
<dt><b><i>RkCreateContext</i></b></dt> 
<dd>Create a new conversion context.</dd> 
<dt><b><i>RkDuplicateContext</i></b></dt> 
<dd>Create a context having the same conversion environment as a specified context.</dd> 
<dt><b><i>RkCloseContext</i></b></dt> 
<dd>Close a specified conversion context.</dd> 
<dt><b><i>RkGetDicList</i></b></dt> 
<dd>Get the names of dictionaries that can be added to the dictionary list.</dd> 
<dt><b><i>RkMountDic</i></b></dt> 
<dd>Mount a dictionary in the dictionary list.</dd> 
<dt><b><i>RkGetMountList</i></b></dt> 
<dd>Get the names of the currently mounted dictionaries. (or characters for RkwResize)</dd> 
<dt><b><i>RkUnmountDic</i></b></dt> 
<dd>Unmount a specified dictionary from the dictionary list.</dd> 
<dt><b><i>RkRemountDic</i></b></dt> 
<dd>Alter the priority order of a dictionary already in the dictionary list.</dd> 
<dt><b><i>RkBgnBun</i></b></dt> 
<dd>Convert the reading of a specified length to kanji.</dd> 
<dt><b><i>RkEndBun</i></b></dt> 
<dd>Terminate kana-kanji conversion.</dd> 
<dt><b><i>RkGoTo</i></b></dt> 
<dd>Set the clause with a specified clause number as the current clause.</dd> 
<dt><b><i>RkLeft</i></b></dt> 
<dd>Move the current clause to the clause to its left.</dd> 
<dt><b><i>RkRight</i></b></dt> 
<dd>Move the current clause to its right.</dd> 
<dt><b><i>RkXfer</i></b></dt> 
<dd>Set the candidate with a specified candidate number as the current candidate.</dd> 
<dt><b><i>RkNext</i></b></dt> 
<dd>Set the next candidate as the current candidate.</dd> 
<dt><b><i>RkPrev</i></b></dt> 
<dd>Set the previous candidate as the current candidate.</dd> 
<dt><b><i>RkNfer</i></b></dt> 
<dd>Set a reading itself as the current candidate.</dd> 
<dt><b><i>RkResize</i></b></dt> 
<dd>Change the reading length of the current clause to <b><i>len</i></b> bytes.</dd> 
<dt><b><i>RkEnlarge</i></b></dt> 
<dd>Enlarge the reading of the current clause.</dd> 
<dt><b><i>RkShorten</i></b></dt> 
<dd>Shorten the reading of the current clause.</dd> 
<dt><b><i>RkStoreYomi</i></b></dt> 
<dd>Change the reading of the current clause to a specified reading, reconverting the subsequent clauses.</dd> 
<dt><b><i>RkGetYomi</i></b></dt> 
<dd>Get the reading of the current clause.</dd> 
<dt><b><i>RkGetKanji</i></b></dt> 
<dd>Get the current candidate for the current clause.</dd> 
<dt><b><i>RkGetKanjiList</i></b></dt> 
<dd>Get all kanji candidates for the current clause.</dd> 
<dt><b><i>RkGetStat</i></b></dt> 
<dd>Get analysis information about the current candidate.</dd> 
<dt><b><i>RkGetLex</i></b></dt> 
<dd>Get morphemic information on each word that makes up the current candidate.</dd> 
<dt><b><i>RkDefineDic</i></b></dt> 
<dd>Define a specified candidate in a dictionary.</dd> 
<dt><b><i>RkDeleteDic</i></b></dt> 
<dd>Delete a specified candidate from a dictionary.</dd>
</dl>
