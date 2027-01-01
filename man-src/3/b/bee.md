---
title: "bee(3)"
name: "bee"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bee/"
description: "bee – BitTorrent Serialization Format Encoder/Decoder"
---

<p>bee – BitTorrent Serialization Format Encoder/Decoder</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require bee ?0.3?</p><p>::bee::encodeString string</p><p>::bee::encodeNumber integer</p><p>::bee::encodeListArgs value...</p><p>::bee::encodeList list</p><p>::bee::encodeDictArgs key value...</p><p>::bee::encodeDict dict</p><p>::bee::decode string ?endvar? ?start?</p><p>::bee::decodeIndices string ?endvar? ?start?</p><p>::bee::decodeChannel chan -command cmdprefix ?-exact? ?-prefix data?</p><p>cmdprefix eof token</p><p>cmdprefix error token message</p><p>cmdprefix value token value</p><p>::bee::decodeCancel token</p><p>::bee::decodePush token string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>bee</b> package provides de- and encoder commands for data in bencoding (speak 'bee'), the serialization format for data and messages used by the BitTorrent protocol.</p> <h2>PUBLIC API</h2> <h3>ENCODER</h3>
<p>The package provides one encoder command for each of the basic forms, and two commands per container, one taking a proper tcl data structure to encode in the container, the other taking the same information as several arguments.</p>
<dl> 
<dt><b>::bee::encodeString</b> <i>string</i></dt> 
<dd>Returns the bee-encoding of the <i>string</i>.</dd> 
<dt><b>::bee::encodeNumber</b> <i>integer</i></dt> 
<dd>Returns the bee-encoding of the <i>integer</i> number.</dd> 
<dt><b>::bee::encodeListArgs</b> <i>value</i>...</dt> 
<dd>Takes zero or more bee-encoded values and returns the bee-encoding of their list.</dd> 
<dt><b>::bee::encodeList</b> <i>list</i></dt> 
<dd>Takes a list of bee-encoded values and returns the bee-encoding of the list.</dd> 
<dt><b>::bee::encodeDictArgs</b> <i>key</i> <i>value</i>...</dt> 
<dd>Takes zero or more pairs of keys and values and returns the bee-encoding of the dictionary they form. The values are expected to be already bee-encoded, but the keys must not be. Their encoding will be done by the command itself.</dd> 
<dt><b>::bee::encodeDict</b> <i>dict</i></dt> 
<dd>Takes a dictionary list of string keys and bee-encoded values and returns the bee-encoding of the list. Note that the keys in the input must not be bee-encoded already. This will be done by the command itself.</dd>
</dl> <h3>DECODER</h3>
<p>The package provides two main decoder commands, one for decoding a string expected to contain a complete data structure, the other for the incremental decoding of bee-values arriving on a channel. The latter command is asynchronous and provides the completed decoded values to the user through a command callback.</p>
<dl> 
<dt><b>::bee::decode</b> <i>string</i> ?<i>endvar</i>? ?<i>start</i>?</dt> 
<dd>Takes the bee-encoding in the string and returns one decoded value. In the case of this being a container all contained values are decoded recursively as well and the result is a properly nested tcl list and/or dictionary. <p>If the optional <i>endvar</i> is set then it is the name of a variable to store the index of the first character <i>after</i> the decoded value into. In other words, if the string contains more than one value then <i>endvar</i> can be used to obtain the position of the bee-value after the bee-value currently decoded. together with <i>start</i>, see below, it is possible to iterate over the string to extract all contained values.</p> <p>The optional <i>start</i> index defaults to <b>0</b>, i.e. the beginning of the string. It is the index of the first character of the bee-encoded value to extract.</p> </dd> 
<dt><b>::bee::decodeIndices</b> <i>string</i> ?<i>endvar</i>? ?<i>start</i>?</dt> 
<dd>Takes the same arguments as <b>::bee::decode</b> and returns the same information in <i>endvar</i>. The result however is different. Instead of the tcl value contained in the <i>string</i> it returns a list describing the value with respect to type and location (indices for the first and last character of the bee-value). In case of a container the structure also contains the same information for all the embedded values. <p>Formally the results for the various types of bee-values are:</p> </dd>
</dl> <dl> 
<dt>string</dt> 
<dd>A list containing three elements:</dd>
</dl> <ul> <li>The constant string <b>string</b>, denoting the type of the value.</li> <li>An integer number greater than or equal to zero. This is the index of the first character of the bee-value in the input <i>string</i>.</li> <li>An integer number greater than or equal to zero. This is the index of the last character of the bee-value in the input <i>string</i>.</li>
</ul> <p><i>Note</i> that this information is present in the results for all four types of bee-values, with only the first element changing according to the type of the value.</p>
<dl> 
<dt>integer</dt> 
<dd>The result is like for strings, except that the type element contains the constant string <b>integer</b>.</dd> 
<dt>list</dt> 
<dd>The result is like before, with two exceptions: One, the type element contains the constant string <b>list</b>. And two, the result actually contains four elements. The last element is new, and contains the index data as described here for all elements of the bee-list.</dd> 
<dt>dictionary</dt> 
<dd>The result is like for strings, except that the type element contains the constant string <b>dict</b>. A fourth element is present as well, with a slightly different structure than for lists. The element is a dictionary mapping from the strings keys of the bee-dictionary to a list containing two elements. The first of them is the index information for the key, and the second element is the index information for the value the key maps to. This structure is the only which contains not only index data, but actual values from the bee-string. While the index information of the keys is unique enough, i.e. serviceable as keys, they are not easy to navigate when trying to find particular element. Using the actual keys makes this much easier.</dd>
</dl> 
<dl> 
<dt><b>::bee::decodeChannel</b> <i>chan</i> <b>-command</b> <i>cmdprefix</i> ?<b>-exact</b>? ?<b>-prefix</b> <i>data</i>?</dt> 
<dd>The command creates a decoder for a series of bee-values arriving on the channel <i>chan</i> and returns its handle. This handle can be used to remove the decoder again. Setting up another bee decoder on <i>chan</i> while a bee decoder is still active will fail with an error message.  </dd>
</dl> <dl> 
<dt><b>-command</b></dt> 
<dd>The command prefix <i>cmdprefix</i> specified by the <i>required</i> option <b>-command</b> is used to report extracted values and exceptional situations (error, and EOF on the channel). The callback will be executed at the global level of the interpreter, with two or three arguments. The exact call signatures are  </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <b>eof</b> <i>token</i></dt> 
<dd>The decoder has reached eof on the channel <i>chan</i>. No further invocations of the callback will be made after this. The channel has already been closed at the time of the call, and the <i>token</i> is not valid anymore as well.</dd> 
<dt><b>cmdprefix</b> <b>error</b> <i>token</i> <i>message</i></dt> 
<dd>The decoder encountered an error, which is not eof. For example a malformed bee-value. The <i>message</i> provides details about the error. The decoder token is in the same state as for eof, i.e. invalid. The channel however is kept open.</dd> 
<dt><b>cmdprefix</b> <b>value</b> <i>token</i> <i>value</i></dt> 
<dd>The decoder received and successfully decoded a bee-value. The format of the equivalent tcl <i>value</i> is the same as returned by <b>::bee::decode</b>. The channel is still open and the decoder token is valid. This means that the callback is able to remove the decoder.</dd>
</dl> 
<dl> 
<dt><b>-exact</b></dt> 
<dd>By default the decoder assumes that the remainder of the data in the channel consists only of bee-values, and reads as much as possible per event, without regard for boundaries between bee-values. This means that if the the input contains non-bee data after a series of bee-value the beginning of that data may be lost because it was already read by the decoder, but not processed. <p>The <b>-exact</b> was made for this situation. When specified the decoder will take care to not read any characters behind the currently processed bee-value, so that any non-bee data is kept in the channel for further processing after removal of the decoder.</p>  </dd> 
<dt><b>-prefix</b></dt> 
<dd>If this option is specified its value is assumed to be the beginning of the bee-value and used to initialize the internal decoder buffer. This feature is required if the creator of the decoder used data from the channel to determine if it should create the decoder or not. Without the option this data would be lost to the decoding.</dd>
</dl> 
<dl> 
<dt><b>::bee::decodeCancel</b> <i>token</i></dt> 
<dd>This command cancels the decoder set up by <b>::bee::decodeChannel</b> and represented by the handle <i>token</i>.</dd> 
<dt><b>::bee::decodePush</b> <i>token</i> <i>string</i></dt> 
<dd>This command appends the <i>string</i> to the internal decoder buffer. It is the runtime equivalent of the option <b>-prefix</b> of <b>::bee::decodeChannel</b>. Use it to push data back into the decoder when the <b>value</b> callback used data from the channel to determine if it should decode another bee-value or not.</dd>
</dl> <h2>FORMAT DEFINITION</h2>
<p>Data in the bee serialization format is constructed from two basic forms, and two container forms. The basic forms are strings and integer numbers, and the containers are lists and dictionaries.</p>
<dl> 
<dt>String <i>S</i></dt> 
<dd>A string <i>S</i> of length <i>L</i> is encoded by the string &quot;<i>L</i><b>:</b><i>S</i>&quot;, where the length is written out in textual form.</dd> 
<dt>Integer <i>N</i></dt> 
<dd>An integer number <i>N</i> is encoded by the string &quot;<b>i</b><i>N</i><b>e</b>&quot;.</dd> 
<dt>List <i>v1</i> ... <i>vn</i></dt> 
<dd>A list of the values <i>v1</i> to <i>vn</i> is encoded by the string &quot;<b>l</b><i>BV1</i>...<i>BVn</i><b>e</b>&quot; where &quot;BV<b>i</b>&quot; is the bee-encoding of the value &quot;v<b>i</b>&quot;.</dd> 
<dt>Dict <i>k1</i> -&gt; <i>v1</i> ...</dt> 
<dd>A dictionary mapping the string key <i>k</i><b>i</b> to the value <i>v</i><b>i</b>, for <b>i</b> in <b>1</b> ... <b>n</b> is encoded by the string &quot;<b>d</b><i>BK</i><b>i</b><i>BV</i><b>i</b>...<b>e</b>&quot; for i in <b>1</b> ... <b>n</b>, where &quot;BK<b>i</b>&quot; is the bee-encoding of the key string &quot;k<b>i</b>&quot;. and &quot;BV<b>i</b>&quot; is the bee-encoding of the value &quot;v<b>i</b>&quot;. <p><i>Note</i>: The bee-encoding does not retain the order of the keys in the input, but stores in a sorted order. The sorting is done for the &quot;raw strings&quot;.</p> </dd>
</dl>
<p>Note that the type of each encoded item can be determined immediately from the first character of its representation:</p>
<dl> 
<dt>i</dt> 
<dd>Integer.</dd> 
<dt>l</dt> 
<dd>List.</dd> 
<dt>d</dt> 
<dd>Dictionary.</dd> 
<dt>[0-9]</dt> 
<dd>String.</dd>
</dl>
<p>By wrapping an integer number into <b>i</b>...<b>e</b> the format makes sure that they are different from strings, which all begin with a digit.</p>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bee</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>BitTorrent, bee, bittorrent, serialization, torrent</p> <h2>CATEGORY</h2>
<p>Networking</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
