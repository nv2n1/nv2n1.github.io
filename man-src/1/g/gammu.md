---

title: "gammu(1)"
name: "gammu"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammu/"
description: "gammu – Does some neat things with your cellular phone or modem."
---

<p>gammu – Does some neat things with your cellular phone or modem.</p> <h2>SYNOPSIS</h2>
<pre><code>gammu [parameters] &lt;command&gt; [options]</code></pre><p>Commands actually indicate which operation should Gammu perform. They can be specified with or without a leading --.</p><h2>DESCRIPTION</h2>
<p>This program is a tool for mobile phones. Many vendors and phones are supported, for actual listing see Gammu Phones Database &lt;https://wammu.eu/phones/&gt;.</p> <h3>Options</h3>
<p>Parameters before command configure gammu behaviour:</p> <dl> 
<dt><b>-c, --config &lt;filename&gt;</b></dt> 
<dd>name of configuration file (see Gammu Configuration File)</dd>
</dl><dl> 
<dt><b>-s, --section &lt;confign&gt;</b></dt> 
<dd>section of config file to use, eg. 42</dd>
</dl><dl> 
<dt><b>-d, --debug &lt;level&gt;</b></dt> 
<dd>debug level (see <b>LogFormat</b> in Gammu Configuration File for possible values)</dd>
</dl><dl> 
<dt><b>-f, --debug-file &lt;filename&gt;</b></dt> 
<dd>file for logging debug messages</dd>
</dl><h3>Phone information commands</h3> <dl> 
<dt><b>battery</b></dt> 
<dd>Displays information about battery and power source.</dd>
</dl><dl> 
<dt><b>getdisplaystatus</b></dt> 

</dl><dl> 
<dt><b>getsecuritystatus</b></dt> 
<dd>Show, if phone wait for security code (like PIN, PUK, etc.) or not</dd>
</dl><dl> 
<dt><b>identify</b></dt> 
<dd>Show the most important phone data.</dd>
</dl><dl> 
<dt><b>monitor [times]</b></dt> 
<dd>Retrieves phone status and writes it continuously to standard output. Press <b>Ctrl</b>+<b>C</b> to interrupt this command. <p>If no parameter is given, the program runs until interrupted, otherwise only given number of iterations is performed.</p> <p>This command outputs almost all information Gammu supports:</p> </dd>
</dl> <ul> <li>Number of contacts, calendar and todo entries, messages, calls, etc.</li> <li>Signal strength.</li> <li>Battery state.</li> <li>Currently used network.</li> <li>Notifications of incoming messages and calls.</li>
</ul>
<h3>Call commands</h3> <dl> 
<dt><b>answercall [id]</b></dt> 
<dd>Answer incoming call.</dd>
</dl><dl> 
<dt><b>cancelcall [id]</b></dt> 
<dd>Cancel incoming call</dd>
</dl><dl> 
<dt><b>canceldiverts</b></dt> 
<dd>Cancel all existing call diverts.</dd>
</dl><dl> 
<dt><b>conferencecall id</b></dt> 
<dd>Initiates a conference call.</dd>
</dl><dl> 
<dt><b>dialvoice number [show|hide]</b></dt> 
<dd>Make voice call from SIM card line set in phone. <p><b>show|hide</b> - optional parameter whether to disable call number indication.</p> </dd>
</dl><dl> 
<dt><b>divert get|set all|busy|noans|outofreach all|voice|fax|data [number timeout]</b></dt> 
<dd>Manage or display call diverts.</dd>
</dl> <dl> 
<dt><b><b>get</b> or <b>set</b></b></dt> 
<dd>whether to get divert information or to set it.</dd> 
<dt><b><b>all</b> or <b>busy</b> or <b>noans</b> or <b>outofreach</b></b></dt> 
<dd>condition when apply divert</dd> 
<dt><b><b>all</b> or <b>voice</b> or <b>fax</b> or <b>data</b></b></dt> 
<dd>call type when apply divert</dd> 
<dt><b>number</b></dt> 
<dd>number where to divert</dd> 
<dt><b>timeout</b></dt> 
<dd>timeout when the diversion will happen</dd>
</dl>
<dl> 
<dt><b>getussd code</b></dt> 
<dd>Retrieves USSD information - dials a service number and reads response.</dd>
</dl><dl> 
<dt><b>holdcall id</b></dt> 
<dd>Holds call.</dd>
</dl><dl> 
<dt><b>maketerminatedcall number length [show|hide]</b></dt> 
<dd>Make voice call from SIM card line set in phone which will be terminated after <b>length</b> seconds.</dd>
</dl><dl> 
<dt><b>senddtmf sequence</b></dt> 
<dd>Plays DTMF sequence. In some phones available only during calls</dd>
</dl><dl> 
<dt><b>splitcall id</b></dt> 
<dd>Splits call.</dd>
</dl><dl> 
<dt><b>switchcall [id]</b></dt> 
<dd>Switches call.</dd>
</dl><dl> 
<dt><b>transfercall [id]</b></dt> 
<dd>Transfers call.</dd>
</dl><dl> 
<dt><b>unholdcall id</b></dt> 
<dd>Unholds call.</dd>
</dl><h3>SMS and EMS commands</h3>
<p>Sending messages might look a bit complicated on first attempt to use. But be patient, the command line has been written in order to allow almost every usage. See EXAMPLE section for some hints on usage.</p>
<p>There is also an option to use gammu-smsd when you want to send or receive more messages and process them automatically.</p> <h3>Introduction to SMS formats</h3>
<p>Gammu has support for many SMS formats like:</p> <dl> 
<dt><b>Nokia Smart Messaging</b></dt> 
<dd>used for monochromatic picture images, downloadable profiles, monochromatic operator logos, monochromatic caller logos and monophonic ringtones</dd> 
<dt><b>Linked SMS</b></dt> 
<dd>both with 8 and 16-bit identification numbers in headers</dd> 
<dt><b>EMS</b></dt> 
<dd>this is SMS format used for saving monochromatic images, monophonic ringtones, animations, text formatting and others</dd> 
<dt><b>MMS notifications</b></dt> 
<dd>contains links where phone should download MMS</dd> 
<dt><b>Alcatel logo messages</b></dt> 
<dd>proprietary format for logos</dd>
</dl><p>You need to ensure that the target phone supports message type you want to send. Otherwise the phone will not be able to display it or will even crash, because firmware of phone did not expect this possibility.</p> <h3>Encoding chars in SMS text</h3>
<p>Text in SMS can be coded using two ways:</p> <h3>GSM Default Alphabet</h3>
<p>With <i>GSM Default Alphabet</i> you can fit at most 160 chars into single SMS (Gammu doesn't support compressing such texts according to GSM standards, but it isn't big limit, because there are no phones supporting them), but they're from limited set:</p> <ul> <li>all Latin small and large</li> <li>all digits</li> <li>some Greek</li> <li>some other national</li> <li>some symbols like @ ! &quot; # &amp; / ( ) % * + = - , . : ; &lt; &gt; ?</li> <li>few others</li>
</ul><h3>Unicode</h3>
<p>With <i>Unicode</i> single SMS can contain at most 70 chars, but these can be any chars including all national and special ones.</p>
<p><b>Warning:</b></p> <p>Please note, that some older phones might have problems displaying such message.</p><h3>Conversion</h3>
<p>Gammu tries to do the best to handle non ASCII characters in your message. Everything is internally handled in Unicode (the input is converted depending on your locales configuration) and in case message uses Unicode the text will be given as such to the message.</p>
<p>Should the message be sent in GSM Default Alphabet, Gammu will try to convert all characters to keep message readable. Gammu does support multi byte encoding for some characters in GSM Default Alphabet (it is needed for <b>^</b> <b>{</b> <b>}</b> <b>\</b> <b>[</b> <b>]</b> <b>~</b> <b>|</b>). The characters which are not present in GSM Default Alphabet are transliterated to closest ASCII equivalent (accents are removed). Remaining not known characters are replaced by question mark.</p> <h3>SMS commands</h3> <dl> 
<dt><b>addsmsfolder name</b></dt> 

</dl><dl> 
<dt><b>deleteallsms folder</b></dt> 
<dd>Delete all SMS from specified SMS folder.</dd>
</dl><dl> 
<dt><b>deletesms folder start [stop]</b></dt> 
<dd>Delete SMS from phone. See description for <b>gammu getsms</b> for info about sms folders naming convention. <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>displaysms ... (options like in sendsms)</b></dt> 
<dd>Displays PDU data of encoded SMS messages. It accepts same parameters and behaves same like sendsms.</dd>
</dl><dl> 
<dt><b>getallsms [-pbk]</b></dt> 
<dd>Get all SMS from phone. In some phones you will have also SMS templates and info about locations used to save Picture Images. With each sms you will see location. If you want to get such sms from phone alone, use <b>gammu getsms</b>. <p>The optional <b>-pbk</b> parameter enables phonebook lookup. When specified, Gammu will read phonebook entries from both phone memory and SIM card, then display contact names alongside phone numbers in the SMS output instead of showing only the phone numbers.</p> </dd>
</dl><dl> 
<dt><b>geteachsms [-pbk]</b></dt> 
<dd>Similarly to <b>gammu getallsms</b>. Difference is, that links all concatenated sms. <p>The optional <b>-pbk</b> parameter works the same as in <b>gammu getallsms</b>, enabling phonebook lookup to display contact names with phone numbers.</p> </dd>
</dl><dl> 
<dt><b>getsms folder start [stop]</b></dt> 
<dd>Get SMS. <p>Locations are numerated from 1.</p> <p>Folder 0 means that sms is being read from &quot;flat&quot; memory (all sms from all folders have unique numbers). It's sometimes emulated by Gammu. You can use it with all phones.</p> <p>Other folders like 1, 2, etc. match folders in phone such as Inbox, Outbox, etc. and each sms has unique number in his folder. Name of folders can depend on your phone (the most often 1=&quot;Inbox&quot;, 2=&quot;Outbox&quot;, etc.). This method is not supported by all phones (for example, not supported by Nokia 3310, 5110, 6110). If work with your phone, use <b>gammu getsmsfolders</b> to get folders list.</p> </dd>
</dl><dl> 
<dt><b>getsmsc [start [stop]]</b></dt> 
<dd>Get SMSC settings from SIM card. <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>getsmsfolders</b></dt> 
<dd>Get names for SMS folders in phone</dd>
</dl><dl> 
<dt><b>savesms TYPE [type parameters] [type options] [-folder id] [-unread] [-read] [-unsent] [-sent] [-sender number] [-smsname name] [-smscset number] [-smscnumber number] [-reply] [-maxsms num]</b></dt> 
<dd>Saves SMS to phone, see below for <b>TYPE</b> options.</dd>
</dl> <dl> 
<dt><b>-smscset number</b></dt> 
<dd>SMSC number will be taken from phone stored SMSC configuration <b>number</b>. <p>Default: 1</p> </dd>
</dl>

<dl> 
<dt><b>-smscnumber number</b></dt> 
<dd>SMSC number</dd>
</dl>

<dl> 
<dt><b>-reply</b></dt> 
<dd>reply SMSC is set</dd>
</dl>

<dl> 
<dt><b>-folder number</b></dt> 
<dd>save to specified folder. <p>Folders are numerated from 1.</p> <p>The most often folder 1 = &quot;Inbox&quot;, 2 = &quot;Outbox&quot;,etc. Use <b>gammu getsmsfolders</b> to get folder list.</p> </dd>
</dl>

<dl> 
<dt><b>-unread</b></dt> 
<dd>makes message unread. In some phones (like 6210) you won't see unread sms envelope after saving such sms. In some phones with internal SMS memory (like 6210) after using it with folder 1 SIM SMS memory will be used</dd>
</dl>

<dl> 
<dt><b>-read</b></dt> 
<dd>makes message read. In some phones with internal SMS memory (like 6210) after using it with folder 1 SIM SMS memory will be used</dd>
</dl>

<dl> 
<dt><b>-unsent</b></dt> 
<dd>makes message unsent</dd>
</dl>

<dl> 
<dt><b>-sent</b></dt> 
<dd>makes message sent</dd>
</dl>

<dl> 
<dt><b>-smsname name</b></dt> 
<dd>set message name</dd>
</dl>

<dl> 
<dt><b>-sender number</b></dt> 
<dd>set sender number (default: <b>Gammu</b>)</dd>
</dl>

<dl> 
<dt><b>-maxsms num</b></dt> 
<dd>Limit maximum number of messages which will be created. If there are more messages, Gammu will terminate with failure.</dd>
</dl>
<p>Types of messages:</p> <dl> 
<dt><b>ANIMATION frames file1 file2...</b></dt> 
<dd>Save an animation as a SMS. You need to give number of frames and picture for each frame. Each picture can be in any picture format which Gammu supports (B/W bmp, gif, wbmp, nol, nlm...).</dd>
</dl>

<dl> 
<dt><b>BOOKMARK file location</b></dt> 
<dd>Read WAP bookmark from file created by <b>gammu backup</b> command and saves in Nokia format as SMS</dd>
</dl>

<dl> 
<dt><b>CALENDAR file location</b></dt> 
<dd>Read calendar note from file created by <b>gammu backup</b> command and saves in VCALENDAR 1.0 format as SMS. The location identifies position of calendar item to be read in backup file (usually 1, but can be useful in case the backup contains more items).</dd>
</dl>

<dl> 
<dt><b>CALLER file</b></dt> 
<dd>Save caller logo as sms in Nokia (Smart Messaging) format - size 72x14, two colors. <p><b>Warning:</b></p> </dd>
</dl> <p>Please note, that it isn't designed for colour logos available for example in DCT4/TIKU - you need to put bitmap file there inside phone using filesystem commands.</p>
<dl> 
<dt><b>USSD</b></dt> 
<dd>Send USSD query instead of SMS. <p>Added in version 1.38.5.</p>  </dd>
</dl>

<dl> 
<dt><b>EMS [-unicode] [-16bit] [-format lcrasbiut] [-text text] [-textutf8 text] [-unicodefiletext file] [-defsound ID] [-defanimation ID] [-tone10 file] [-tone10long file] [-tone12 file] [-tone12long file] [-toneSE file] [-toneSElong file] [-fixedbitmap file] [-variablebitmap file] [-variablebitmaplong file] [-animation frames file1 ...] [-protected number]</b></dt> 
<dd>Saves EMS sequence. All format specific parameters (like <b>-defsound</b>) can be used few times.</dd>
</dl> <dl> 
<dt><b>-text</b></dt> 
<dd>adds text</dd>
</dl>

<dl> 
<dt><b>-textutf8</b></dt> 
<dd>adds UTF-8 text</dd>
</dl>

<dl> 
<dt><b>-unicodefiletext</b></dt> 
<dd>adds text from Unicode file</dd>
</dl>

<dl> 
<dt><b>-defanimation</b></dt> 
<dd>adds default animation with ID specified by user. ID for different phones are different.</dd>
</dl>

<dl> 
<dt><b>-animation</b></dt> 
<dd>adds &quot;frames&quot; frames read from file1, file2, etc.</dd>
</dl>

<dl> 
<dt><b>-defsound</b></dt> 
<dd>adds default sound with ID specified by user. ID for different phones are different.</dd>
</dl>

<dl> 
<dt><b>-tone10</b></dt> 
<dd>adds IMelody version 1.0 read from RTTL or other compatible file</dd>
</dl>

<dl> 
<dt><b>-tone10long</b></dt> 
<dd>IMelody version 1.0 saved in one of few SMS with UPI. Phones compatible with UPI (like Sony-Ericsson phones) will read such ringtone as one</dd>
</dl>

<dl> 
<dt><b>-tone12</b></dt> 
<dd>adds IMelody version 1.2 read from RTTL or other compatible file</dd>
</dl>

<dl> 
<dt><b>-tone12long</b></dt> 
<dd>IMelody version 1.2 saved in one of few SMS with UPI. Phones compatible with UPI (like Sony-Ericsson phones) will read such ringtone as one</dd>
</dl>

<dl> 
<dt><b>-toneSE</b></dt> 
<dd>adds IMelody in &quot;short&quot; form supported by Sony-Ericsson phones</dd>
</dl>

<dl> 
<dt><b>-toneSElong</b></dt> 
<dd>add Sony-Ericsson IMelody saved in one or few SMS with UPI</dd>
</dl>

<dl> 
<dt><b>-variablebitmap</b></dt> 
<dd>bitmap in any size saved in one SMS</dd>
</dl>

<dl> 
<dt><b>-variablebitmaplong</b></dt> 
<dd>bitmap with maximum size 96x128 saved in one or few sms</dd>
</dl>

<dl> 
<dt><b>-fixedbitmap</b></dt> 
<dd>bitmap 16x16 or 32x32</dd>
</dl>

<dl> 
<dt><b>-protected</b></dt> 
<dd>all ringtones and bitmaps after this parameter (excluding default ringtones and logos) will be &quot;protected&quot; (in phones compatible with ODI like SonyEricsson products it won't be possible to forward them from phone menu)</dd>
</dl>

<dl> 
<dt><b>-16bit</b></dt> 
<dd>Gammu uses SMS headers with 16-bit numbers for saving linking info in SMS (it means less chars available for user in each SMS)</dd>
</dl>

<dl> 
<dt><b>-format lcrasbiut</b></dt> 
<dd>last text will be formatted. You can use combinations of chars: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Character</td> <td>Formatting</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>l</b></td> <td>left aligned</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>c</b></td> <td>centered</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>r</b></td> <td>right aligned</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>a</b></td> <td>large font</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>s</b></td> <td>small font</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>b</b></td> <td>bold font</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>i</b></td> <td>italic font</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>u</b></td> <td>underlined font</td> </tr> <tr> <td style="border-right-style: solid;"><b>t</b></td> <td>strikethrough font</td> </tr> </table> </dd>
</dl>

<dl> 
<dt><b>MMSINDICATOR URL Title Sender</b></dt> 
<dd>Creates a MMS indication SMS. It contains URL where the actual MMS payload is stored which needs to be SMIL encoded. The phone usually downloads the MMS data using special APN, which does not count to transmitted data, however there might be limitations which URLs can be accessed.</dd>
</dl>

<dl> 
<dt><b>MMSSETTINGS file location</b></dt> 
<dd>Saves a message with MMS configuration. The configuration will be read from Gammu backup file from given location.</dd>
</dl>

<dl> 
<dt><b>OPERATOR file [-netcode netcode] [-biglogo]</b></dt> 
<dd>Save operator logo as sms in Nokia (Smart Messaging) format - size 72x14 in two colors.</dd>
</dl> <dl> 
<dt><b>-biglogo</b></dt> 
<dd>Use 78x21 formatted logo instead of standard 72x14.</dd>
</dl>
<p><b>Note:</b></p> <p>This isn't designed for colour logos available for example in newer phones - you need to put bitmap file there inside phone using filesystem commands.</p>
<dl> 
<dt><b>PICTURE file [-text text] [-textutf8 text] [-unicode] [-alcatelbmmi]</b></dt> 
<dd>Read bitmap from 2 colors file (bmp, nlm, nsl, ngg, nol, wbmp, etc.), format into bitmap in Smart Messaging (72x28, 2 colors, called often Picture Image and saved with text) or Alcatel format and send/save over SMS.</dd>
</dl>

<dl> 
<dt><b>PROFILE [-name name] [-bitmap bitmap] [-ringtone ringtone]</b></dt> 
<dd>Read ringtone (RTTL) format, bitmap (Picture Image size) and name, format into Smart Messaging profile and send/save as SMS. <p><b>Warning:</b></p> </dd>
</dl> <p>Please note, that this format is abandoned by Nokia and supported by some (older) devices only like Nokia 3310.</p>
<dl> 
<dt><b>RINGTONE file [-long] [-scale]</b></dt> 
<dd>Read RTTL ringtone from file and save as SMS into SIM/phone memory. Ringtone is saved in Nokia (Smart Messaging) format.</dd>
</dl> <dl> 
<dt><b>-long</b></dt> 
<dd>ringtone is saved using Profile style. It can be longer (and saved in 2 SMS), but decoded only by newer phones (like 33xx)</dd>
</dl>

<dl> 
<dt><b>-scale</b></dt> 
<dd>ringtone will have Scale info for each note. It will allow one to edit it correctly later in phone composer (for example, in 33xx)</dd>
</dl>

<dl> 
<dt><b>SMSTEMPLATE [-unicode] [-text text] [-textutf8 text] [-unicodefiletext file] [-defsound ID] [-defanimation ID] [-tone10 file] [-tone10long file] [-tone12 file] [-tone12long file] [-toneSE file] [-toneSElong file] [-variablebitmap file] [-variablebitmaplong file] [-animation frames file1 ...]</b></dt> 
<dd>Saves a SMS template (for Alcatel phones).</dd>
</dl>

<dl> 
<dt><b>TEXT [-inputunicode] [-16bit] [-flash] [-len len] [-autolen len] [-unicode] [-enablevoice] [-disablevoice] [-enablefax] [-disablefax] [-enableemail] [-disableemail] [-voidsms] [-replacemessages ID] [-replacefile file] [-text msgtext] [-textutf8 msgtext]</b></dt> 
<dd>Take text from stdin (or commandline if -text specified) and save as text SMS into SIM/phone memory.</dd>
</dl> <dl> 
<dt><b>-flash</b></dt> 
<dd>Class 0 SMS (should be displayed after receiving on recipients' phone display after receiving without entering Inbox)</dd>
</dl>

<dl> 
<dt><b>-len len</b></dt> 
<dd>specify, how many chars will be read. When use this option and text will be longer than 1 SMS, will be split into more linked SMS</dd>
</dl>

<dl> 
<dt><b>-autolen len</b></dt> 
<dd>specify, how many chars will be read. When use this option and text will be longer than 1 SMS, will be split into more linked SMS. Coding type (SMS default alphabet/Unicode) is set according to input text</dd>
</dl>

<dl> 
<dt><b>-enablevoice</b></dt> 
<dd>sms will set voice mail indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-disablevoice</b></dt> 
<dd>sms will not set voice mail indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-enablefax</b></dt> 
<dd>sms will set fax indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-disablefax</b></dt> 
<dd>sms will not set fax indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-enableemail</b></dt> 
<dd>sms will set email indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-disableemail</b></dt> 
<dd>sms will not set email indicator. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-voidsms</b></dt> 
<dd>many phones after receiving it won't display anything, only beep, vibrate or turn on light. Text will be cut to 1 sms.</dd>
</dl>

<dl> 
<dt><b>-unicode</b></dt> 
<dd>SMS will be saved in Unicode format <p><b>Note:</b></p> </dd>
</dl> <p>The <b>~</b> char in SMS text and <b>-unicode</b> option (Unicode coding required) can cause text of SMS after <b>~</b> char blink in some phones (like Nokia 33xx).</p>
<dl> 
<dt><b>-inputunicode</b></dt> 
<dd>input text is in Unicode. <p><b>Note:</b></p> </dd>
</dl> <p>You can create Unicode file using WordPad in Windows (during saving select &quot;Unicode Text Document&quot; format). In Unix can use for example YUdit or vim.</p>
<dl> 
<dt><b>-text</b></dt> 
<dd>get text from command line instead of stdin.</dd>
</dl>

<dl> 
<dt><b>-textutf8</b></dt> 
<dd>get text in UTF-8 from command line instead of stdin. <p><b>Note:</b></p> </dd>
</dl> <p>Gammu detects your locales and uses by default encoding based on this. Use this option only when you know the input will be in UTF-8 in all cases.</p>
<dl> 
<dt><b>-16bit</b></dt> 
<dd>Gammu uses SMS headers with 16-bit numbers for saving linking info in SMS (it means less chars available for user in each SMS)</dd>
</dl>

<dl> 
<dt><b>-replacemessages ID</b></dt> 
<dd><b>ID</b> can be 1..7. When you will use option and send more single SMS to one recipient with the same ID, each another SMS will replace each previous with the same ID</dd>
</dl>

<dl> 
<dt><b>-replacefile file</b></dt> 
<dd>File with replacement table in unicode (UCS-2), preferably with byte order mark (BOM). It contains pairs of chars, first one is to replace, second is replacement one. The replacement is done after reading text for the message. <p>For example replacement <b>1</b> (0x0061) with <b>a</b> (0x0031) would be done by file with following content (hex dump, first two bytes is BOM):</p> </dd>
</dl> 
<pre>ff fe 61 00 31 00
</pre>

<dl> 
<dt><b>TODO file location</b></dt> 
<dd>Saves a message with a todo entry. The content will be read from any backup format which Gammu supports and from given location.</dd>
</dl>

<dl> 
<dt><b>VCARD10|VCARD21 file SM|ME location [-nokia]</b></dt> 
<dd>Read phonebook entry from file created by <b>gammu backup</b> command and saves in VCARD 1.0 (only name and default number) or VCARD 2.1 (all entry details with all numbers, text and name) format as SMS. The location identifies position of contact item to be read in backup file (usually 1, but can be useful in case the backup contains more items).</dd>
</dl>

<dl> 
<dt><b>WAPINDICATOR URL Title</b></dt> 
<dd>Saves a SMS with a WAP indication for given URL and title.</dd>
</dl>

<dl> 
<dt><b>WAPSETTINGS file location DATA|GPRS</b></dt> 
<dd>Read WAP settings from file created by <b>gammu backup</b> command and saves in Nokia format as SMS</dd>
</dl>
<dl> 
<dt><b>sendsms TYPE destination [type parameters] [type options] [-smscset number] [-smscnumber number] [-reply] [-report] [-validity HOUR|6HOURS|DAY|3DAYS|WEEK|MAX] [-save [-folder number]]</b></dt> 
<dd>Sends a message to a <b>destination</b> number, most parameters are same as for <b>gammu savesms</b>.</dd>
</dl> <dl> 
<dt><b>-save</b></dt> 
<dd>will also save message which is being sent</dd>
</dl>

<dl> 
<dt><b>-report</b></dt> 
<dd>request delivery report for message</dd>
</dl>

<dl> 
<dt><b>-validity HOUR|6HOURS|DAY|3DAYS|WEEK|MAX</b></dt> 
<dd>sets how long will be the message valid (SMSC will the discard the message after this time if it could not deliver it).</dd>
</dl>
<dl> 
<dt><b>setsmsc location number</b></dt> 
<dd>Set SMSC settings on SIM card. This keeps all SMSC configuration intact, it just changes the SMSC number. <p>Locations are numerated from 1.</p> </dd>
</dl><h3>Memory (phonebooks and calls) commands</h3> <h3>Memory types</h3>
<p>Gammu recognizes following memory types:</p> <dl> 
<dt><b><b>DC</b></b></dt> 
<dd>Dialled calls</dd> 
<dt><b><b>MC</b></b></dt> 
<dd>Missed calls</dd> 
<dt><b><b>RC</b></b></dt> 
<dd>Received calls</dd> 
<dt><b><b>ON</b></b></dt> 
<dd>Own numbers</dd> 
<dt><b><b>VM</b></b></dt> 
<dd>voice mailbox</dd> 
<dt><b><b>SM</b></b></dt> 
<dd>SIM phonebook</dd> 
<dt><b><b>ME</b></b></dt> 
<dd>phone internal phonebook</dd> 
<dt><b><b>FD</b></b></dt> 
<dd>fixed dialling</dd> 
<dt><b><b>SL</b></b></dt> 
<dd>sent SMS log</dd>
</dl><h3>Memory commands</h3> <dl> 
<dt><b>deleteallmemory DC|MC|RC|ON|VM|SM|ME|MT|FD|SL</b></dt> 
<dd>Deletes all entries from specified memory type. <p>For memory types description see Memory types.</p> </dd>
</dl><dl> 
<dt><b>deletememory DC|MC|RC|ON|VM|SM|ME|MT|FD|SL start [stop]</b></dt> 
<dd>Deletes entries in specified range from specified memory type. <p>For memory types description see Memory types.</p> </dd>
</dl><dl> 
<dt><b>getallmemory DC|MC|RC|ON|VM|SM|ME|MT|FD|SL</b></dt> 
<dd>Get all memory locations from phone. <p>For memory types description see Memory types.</p> </dd>
</dl><dl> 
<dt><b>getmemory DC|MC|RC|ON|VM|SM|ME|MT|FD|SL start [stop [-nonempty]]</b></dt> 
<dd>Get memory location from phone. <p>For memory types description see Memory types.</p> <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>getspeeddial start [stop]</b></dt> 
<dd>Gets speed dial choices.</dd>
</dl><dl> 
<dt><b>searchmemory text</b></dt> 
<dd>Scans all memory entries for given text. It performs case insensitive substring lookup. You can interrupt searching by pressing <b>Ctrl</b>+<b>C</b>.</dd>
</dl><h3>Filesystem commands</h3>
<p>Gammu allows one to access phones using native protocol (Nokias) or OBEX. Your phone can also support usb storage, which is handled on the operating system level and Gammu does not use that.</p> <dl> 
<dt><b>addfile folderID name [-type JAR|BMP|PNG|GIF|JPG|MIDI|WBMP|AMR|3GP|NRT] [-readonly] [-protected] [-system] [-hidden] [-newtime]</b></dt> 
<dd>Add file with specified name to folder with specified folder ID.</dd>
</dl> <dl> 
<dt><b>-type</b></dt> 
<dd>File type was required for filesystem 1 in Nokia phones (current filesystem 2 doesn't need this).</dd>
</dl>

<dl> 
<dt><b>-readonly</b></dt> 
<dd>Sets the read only attribute.</dd>
</dl>

<dl> 
<dt><b>-protected</b></dt> 
<dd>Sets the protected attribute (file can't be for example forwarded from phone menu).</dd>
</dl>

<dl> 
<dt><b>-system</b></dt> 
<dd>Sets the system attribute.</dd>
</dl>

<dl> 
<dt><b>-hidden</b></dt> 
<dd>Sets the hidden attribute (file is hidden from phone menu).</dd>
</dl>

<dl> 
<dt><b>-newtime</b></dt> 
<dd>After using it date/time of file modification will be set to moment of uploading.</dd>
</dl>
<dl> 
<dt><b>addfolder parentfolderID name</b></dt> 
<dd>Create a folder in phone with specified name in a folder with specified folder ID.</dd>
</dl><dl> 
<dt><b>deletefiles fileID</b></dt> 
<dd>Delete files with given IDs.</dd>
</dl><dl> 
<dt><b>deletefolder name</b></dt> 
<dd>Delete folder with given ID.</dd>
</dl><dl> 
<dt><b>getfilefolder fileID [fileID ...]</b></dt> 
<dd>Retrieve files or all files from folder with given IDs from a phone filesystem.</dd>
</dl><dl> 
<dt><b>getfiles fileID [fileID ...]</b></dt> 
<dd>Retrieve files with given IDs from a phone filesystem.</dd>
</dl><dl> 
<dt><b>getfilesystem [-flatall|-flat]</b></dt> 
<dd>Display info about all folders and files in phone memory/memory card. By default there is tree displayed, you can change it:</dd>
</dl> <dl> 
<dt><b>-flatall</b></dt> 
<dd>there are displayed full file/folder details like ID (first parameter in line)</dd>
</dl>

<dl> 
<dt><b>-flat</b></dt> 

</dl>
<p><b>Note:</b></p> <p>In some phones (like N6230) content of some folders (with more files) can be cut (only part of files will be displayed) for example on infrared connection. This is not Gammu issue, but phone firmware problem.</p><dl> 
<dt><b>getfilesystemstatus</b></dt> 
<dd>Display info filesystem status - number of bytes available, used or used by some specific content.</dd>
</dl><dl> 
<dt><b>getfolderlisting folderID</b></dt> 
<dd>Display files and folders available in folder with given folder ID. You can get ID's using getfilesystem -flatall. <p><b>Warning:</b></p> </dd>
</dl> <p>Please note, that in some phones (like N6230) content of some folders (with more files) can be cut (only part of files will be displayed) for example on infrared connection. This is not Gammu issue, but phone firmware problem.</p><dl> 
<dt><b>getrootfolders</b></dt> 
<dd>Display info about drives available in phone/memory card.</dd>
</dl><dl> 
<dt><b>sendfile name</b></dt> 
<dd>Sends file to a phone. It's up to phone to decide where to store this file and how to handle it (for example when you send vCard or vCalendar, most of phones will offer you to import it.</dd>
</dl><dl> 
<dt><b>setfileattrib folderID [-system] [-readonly] [-hidden] [-protected]</b></dt> 

</dl><h3>Logo and pictures commands</h3>
<p>These options are mainly (there are few exceptions) for monochromatic logos and images available in older phones. Recognized file formats: xpm (only saving), 2-colors bmp, nlm, nsl, ngg, nol, wbmp, gif (for Samsung).</p>
<p>In new models all bitmaps are saved in filesystem and should go into filesystem section</p> <dl> 
<dt><b>copybitmap inputfile [outputfile [OPERATOR|PICTURE|STARTUP|CALLER]]</b></dt> 
<dd>Allow one to convert logos files to another. When give ONLY inputfile, output will be written to stdout using ASCII art. When give output file and format, in some file formats (like NLM) will be set indicator informing about logo type to given.</dd>
</dl><dl> 
<dt><b>getbitmap TYPE [type options]</b></dt> 
<dd>Reads bitmap from phone, following types are supported:</dd>
</dl> <dl> 
<dt><b>CALLER location [file]</b></dt> 
<dd>Get caller group logo from phone. Locations 1-5.</dd>
</dl>

<dl> 
<dt><b>DEALER</b></dt> 
<dd>In some models it's possible to save dealer welcome note - text displayed during enabling phone, which can't be edited from phone menu. Here you can get it.</dd>
</dl>

<dl> 
<dt><b>OPERATOR [file]</b></dt> 
<dd>Get operator logo (picture displayed instead of operator name) from phone.</dd>
</dl>

<dl> 
<dt><b>PICTURE location [file]</b></dt> 
<dd>Get Picture Image from phone.</dd>
</dl>

<dl> 
<dt><b>STARTUP [file]</b></dt> 
<dd>Get static startup logo from phone. Allow one to save it in file.</dd>
</dl>

<dl> 
<dt><b>TEXT</b></dt> 
<dd>Get startup text from phone.</dd>
</dl>
<dl> 
<dt><b>setbitmap TYPE [type options]</b></dt> 
<dd>Sets bitmap in phone, following types are supported:</dd>
</dl> <dl> 
<dt><b>CALLER location [file]</b></dt> 
<dd>Set caller logo.</dd>
</dl>

<dl> 
<dt><b>COLOUROPERATOR [fileID [netcode]]</b></dt> 
<dd>Sets color operator logo in phone.</dd>
</dl>

<dl> 
<dt><b>COLOURSTARTUP [fileID]</b></dt> 

</dl>

<dl> 
<dt><b>DEALER text</b></dt> 
<dd>Sets welcome message configured by dealer, which usually can not be changed in phone menus.</dd>
</dl>

<dl> 
<dt><b>OPERATOR [file [netcode]]</b></dt> 
<dd>Set operator logo in phone. When won't give file and netcode, operator logo will be removed from phone. When will give only filename, operator logo will be displayed for your current GSM operator. When you give additionally network code, it will be displayed for this operator.</dd>
</dl>

<dl> 
<dt><b>PICTURE file location [text]</b></dt> 
<dd>Sets picture image in phone.</dd>
</dl>

<dl> 
<dt><b>STARTUP file|1|2|3</b></dt> 
<dd>Set startup logo in phone. It can be static (then you will have to give file name) or one of predefined animated (only some phones like Nokia 3310 or 3330 supports it, use location 1, 2 or 3 for these).</dd>
</dl>

<dl> 
<dt><b>TEXT text</b></dt> 
<dd>Sets startup text in phone.</dd>
</dl>

<dl> 
<dt><b>WALLPAPER fileID</b></dt> 
<dd>Sets wallpaper in phone.</dd>
</dl>
<h3>Ringtones commands</h3>
<p>Ringtones are mostly supported only for older phones. For recent phones you usually just upload them to some folder in phone filesystem.</p>
<p>There are recognized various file formats by options described below: rttl, binary format created for Gammu, mid (saving), re (reading), ott, communicator, ringtones format found in fkn.pl, wav (saving), ime/imy (saving), rng, mmf (for Samsung).</p> <dl> 
<dt><b>copyringtone source destination [RTTL|BINARY]</b></dt> 
<dd>Copy source ringtone to destination.</dd>
</dl><dl> 
<dt><b>getphoneringtone location [file]</b></dt> 
<dd>Get one of &quot;default&quot; ringtones and saves into file</dd>
</dl><dl> 
<dt><b>getringtone location [file]</b></dt> 
<dd>Get ringtone from phone in RTTL or BINARY format. <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>getringtoneslist</b></dt> 

</dl><dl> 
<dt><b>playringtone file</b></dt> 
<dd>Play approximation of ringtone over phone buzzer. File can be in RTTL or BINARY (Nokia DCT3) format.</dd>
</dl><dl> 
<dt><b>playsavedringtone number</b></dt> 
<dd>Play one of built-in ringtones. This option is available for DCT4 phones. For getting ringtones list use <b>gammu getringtoneslist</b>.</dd>
</dl><dl> 
<dt><b>setringtone file [-location location] [-scale] [-name name]</b></dt> 
<dd>Set ringtone in phone. When don't give location, it will be written &quot;with preview&quot; (in phones supporting this feature like 61xx or 6210).</dd>
</dl> <dl> 
<dt><b>-scale</b></dt> 
<dd>Scale information will be added to each note of RTTL ringtone. It will avoid scale problems available during editing ringtone in composer from phone menu (for example, in Nokia 33xx).</dd>
</dl>
<p><b>Note:</b></p> <p>When use <b>~</b> char in ringtone name, in some phones (like 33xx) name will blink later in phone menus.</p><h3>Calendar notes commands</h3>
<p>In Nokia 3310, 3315 and 3330 these are named &quot;Reminders&quot; and have some limitations (depending on phone firmware version).</p> <dl> 
<dt><b>deletecalendar start [stop]</b></dt> 
<dd>Deletes selected calendar entries in phone.</dd>
</dl><dl> 
<dt><b>getallcalendar</b></dt> 
<dd>Retrieves all calendar entries from phone.</dd>
</dl><dl> 
<dt><b>getcalendar start [stop]</b></dt> 
<dd>Retrieves selected calendar entries from phone.</dd>
</dl><h3>To do list commands</h3> <dl> 
<dt><b>deletetodo start [stop]</b></dt> 
<dd>Deletes selected todo entries in phone.</dd>
</dl><dl> 
<dt><b>getalltodo</b></dt> 
<dd>Retrieves all todo entries from phone.</dd>
</dl><dl> 
<dt><b>gettodo start [stop]</b></dt> 
<dd>Retrieves selected todo entries from phone.</dd>
</dl><h3>Notes commands</h3> <dl> 
<dt><b>getallnotes</b></dt> 
<dd>Reads all notes from the phone. <p><b>Note:</b></p> </dd>
</dl> <p>Not all phones supports this function, especially most Sony Ericsson phones even if they have notes inside phone.</p><h3>Date, time and alarm commands</h3> <dl> 
<dt><b>getalarm [start]</b></dt> 
<dd>Get alarm from phone, if no location is specified, 1 is used.</dd>
</dl><dl> 
<dt><b>getdatetime</b></dt> 
<dd>Get date and time from phone</dd>
</dl><dl> 
<dt><b>setalarm hour minute</b></dt> 
<dd>Sets repeating alarm in phone on selected time.</dd>
</dl><dl> 
<dt><b>setdatetime [HH:MM[:SS]] [YYYY/MM/DD]</b></dt> 
<dd>Set date and time in phone to date and time set in computer. Please note, that this option doesn't show clock on phone screen. It only set date and time. <p><b>Note:</b></p> </dd>
</dl> <p>You can make such synchronization each time, when will connect your phone and use Gammu. See <b>SynchronizeTime</b> in Gammu Configuration File for details.</p><h3>Categories commands</h3>
<p><b>Note:</b></p> <p>Categories are supported only on few phones (Alcatel).</p><dl> 
<dt><b>addcategory TODO|PHONEBOOK text</b></dt> 

</dl><dl> 
<dt><b>getallcategory TODO|PHONEBOOK</b></dt> 

</dl><dl> 
<dt><b>getcategory TODO|PHONEBOOK start [stop]</b></dt> 

</dl><dl> 
<dt><b>listmemorycategory text|number</b></dt> 

</dl><dl> 
<dt><b>listtodocategory text|number</b></dt> 

</dl><h3>Backing up and restoring commands</h3> <dl> 
<dt><b>addnew file [-yes] [-memory ME|SM|..]</b></dt> 
<dd>Adds data written in file created using <b>gammu backup</b> command. All things backed up <b>gammu backup</b> can be restored (when made backup to Gammu text file). <p>Please note that this adds all content of backup file to phone and does not care about current data in the phone (no duplicates are detected).</p> <p>Use -yes parameter to answer yes to all questions (you want to automatically restore all data).</p> <p>Use -memory parameter to force usage of defined memory type for storing entries regardless what backup format says.</p> </dd>
</dl><dl> 
<dt><b>addsms folder file [-yes]</b></dt> 
<dd>Adds SMSes from file (format like <b>gammu backupsms</b> uses) to selected folder in phone.</dd>
</dl><dl> 
<dt><b>backup file [-yes]</b></dt> 
<dd>Backup your phone to file. It's possible to backup (depends on phone and backup format):</dd>
</dl> <ul> <li>phonebook from SIM and phone memory</li> <li>calendar notes</li> <li>SMSC settings</li> <li>operator logo</li> <li>startup (static) logo or startup text</li> <li>WAP bookmarks</li> <li>WAP settings</li> <li>caller logos and groups</li> <li>user ringtones</li>
</ul>
<p>There are various backup formats supported and the backup format is guessed based on file extension:</p> <ul> <li><b>.lmb</b> - Nokia backup, supports contacts, caller logos and startup logo.</li> <li><b>.vcs</b> - vCalendar, supports calendar and todo.</li> <li><b>.vcf</b> - vCard, supports contacts.</li> <li><b>.ldif</b> - LDAP import, supports contacts.</li> <li><b>.ics</b> - iCalendar, supports calendar and todo.</li> <li>Any other extension is Gammu backup file and it supports all data mentioned above, see Backup Format for more details.</li>
</ul>
<p>By default this command is interactive and asks which items tou want to backup.</p>
<p>Use -yes for answering yes to all questions.</p><dl> 
<dt><b>backupsms file [-yes|-all]</b></dt> 
<dd>Stores all SMSes from phone to file into SMS Backup Format. <p>By default this command is interactive and asks which folders you want to backup and whether you want to remove messages from phone afterwards.</p> <p>Use -yes for answering yes to all questions (backup all messages and delete them from phone), or -all to just backup all folders while keeping messages in phone.</p> </dd>
</dl><dl> 
<dt><b>restore file [-yes]</b></dt> 
<dd> <p><b>Warning:</b></p> </dd>
</dl> <p>Please note that restoring deletes all current content in phone. If you want only to add entries to phone, use <b>gammu addnew</b>.</p><p>Restore settings written in file created using <b>gammu backup</b> command.</p>
<p>In some phones restoring calendar notes will not show error, but won't be done, when phone doesn't have set clock inside.</p><dl> 
<dt><b>restoresms file [-yes]</b></dt> 
<dd> <p><b>Warning:</b></p> </dd>
</dl> <p>Please note that this overwrites existing messages in phone (if it supports it).</p><p>Restores SMSes from file (format like <b>gammu backupsms</b> uses) to selected folder in phone.</p><dl> 
<dt><b>savefile TYPE [type options]</b></dt> 
<dd>Converts between various file formats supported by Gammu, following types are supported:</dd>
</dl> <dl> 
<dt><b>BOOKMARK target.url file location</b></dt> 
<dd>Converts backup format supported by Gammu to vBookmark file.</dd>
</dl>

<dl> 
<dt><b>CALENDAR target.vcs file location</b></dt> 
<dd>Allows one to convert between various backup formats which gammu supports for calendar events. The file type is guessed (for input file guess is based on extension and file content, for output solely on extension).</dd>
</dl>

<dl> 
<dt><b>TODO target.vcs file location</b></dt> 
<dd>Allows one to convert between various backup formats which gammu supports for todo events. The file type is guessed (for input file guess is based on extension and file content, for output solely on extension).</dd>
</dl>

<dl> 
<dt><b>VCARD10|VCARD21 target.vcf file SM|ME location</b></dt> 
<dd>Allows one to convert between various backup formats which gammu supports for phonebook events. The file type is guessed (for input file guess is based on extension and file content, for output solely on extension).</dd>
</dl>
<p><b>See also:</b></p> <p><b>gammu convertbackup</b></p><dl> 
<dt><b>convertbackup source.file output.file</b></dt> 
<dd>Added in version 1.28.94.  <p>Converts backup between formats supported by Gammu. Unlike <b>gammu savefile</b>, this does not give you any options what to convert, it simply takes converts all what can be saved into output file.</p> <p><b>See also:</b></p> </dd>
</dl> <p><b>gammu savefile</b></p><h3>Nokia specific commands</h3> <dl> 
<dt><b>nokiaaddfile TYPE [type options]</b></dt> 
<dd>Uploads file to phone to specific location for the type:</dd>
</dl> <dl> 
<dt><b>APPLICATION|GAME file [-readonly] [-overwrite] [-overwriteall]</b></dt> 
<dd>Install the <b>*.jar/*.jad</b> file pair of a midlet in the application or game menu of the phone. You need to specify filename without the jar/jad suffix, both will be added automatically.</dd>
</dl> <dl> 
<dt><b>-overwrite</b></dt> 
<dd>Delete the application's .jad and .jar files before installing, but doesn't delete the application data.</dd>
</dl>

<dl> 
<dt><b>-overwriteall</b></dt> 
<dd>Delete the application (same as <b>-overwrite</b>) and all it's data.</dd>
</dl>
<p>You can use jadmaker to generate a .jad file from a .jar file.</p>

<dl> 
<dt><b>GALLERY|GALLERY2|CAMERA|TONES|TONES2|RECORDS|VIDEO|PLAYLIST|MEMORYCARD file [-name name] [-protected] [-readonly] [-system] [-hidden] [-newtime]</b></dt> 

</dl>
<dl> 
<dt><b>nokiaaddplaylists</b></dt> 
<dd>Goes through phone memory and generated playlist for all music files found. <p>To manually manage playlists:</p> </dd>
</dl> 
<pre>gammu addfile a:\\predefplaylist filename.m3u
</pre>
<p>Will add playlist filename.m3u</p> 
<pre>gammu getfilesystem
</pre>
<p>Will get list of all files (including names of files with playlists)</p> 
<pre>gammu deletefiles a:\\predefplaylist\\filename.m3u
</pre>
<p>Will delete playlist filename.m3u</p>
<p>Format of m3u playlist is easy (standard mp3 playlist):</p>
<p>First line is <b>#EXTM3U</b>, next lines contain names of files (<b>b:\file1.mp3</b>, <b>b:\folder1\file2.mp3</b>, etc.). File needs t have <b>\r\n</b> terminated lines. So just run <b>unix2dos</b> on the resulting file before uploading it your your phone.</p><dl> 
<dt><b>nokiacomposer file</b></dt> 
<dd>Show, how to enter RTTL ringtone in composer existing in many Nokia phones (and how should it look like).</dd>
</dl><dl> 
<dt><b>nokiadebug filename [[v11-22] [,v33-44]...]</b></dt> 

</dl><dl> 
<dt><b>nokiadisplayoutput</b></dt> 

</dl><dl> 
<dt><b>nokiadisplaytest number</b></dt> 

</dl><dl> 
<dt><b>nokiagetadc</b></dt> 

</dl><dl> 
<dt><b>nokiagetoperatorname</b></dt> 
<dd>6110.c phones have place for name for one GSM network (of course, with flashing it's possible to change all names, but Gammu is not flasher ;-)). You can get this name using this option.</dd>
</dl><dl> 
<dt><b>nokiagetpbkfeatures memorytype</b></dt> 

</dl><dl> 
<dt><b>nokiagett9</b></dt> 
<dd>This option should display T9 dictionary content from DCT4 phones.</dd>
</dl><dl> 
<dt><b>nokiagetvoicerecord location</b></dt> 
<dd>Get voice record from location and save to WAV file. File is coded using GSM 6.10 codec (available for example in win32). Name of file is like name of voice record in phone. <p>Created WAV files require GSM 6.10 codec to be played. In Win XP it's included by Microsoft. If you deleted it by accident in this operating system, make such steps:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Control Panel</dd> 
<dt>2.</dt> 
<dd>Add hardware</dd> 
<dt>3.</dt> 
<dd>click Next</dd> 
<dt>4.</dt> 
<dd>select &quot;Yes. I have already connected the hardware</dd> 
<dt>5.</dt> 
<dd>select &quot;Add a new hardware device</dd> 
<dt>6.</dt> 
<dd>select &quot;Install the hardware that I manually select from a list</dd> 
<dt>7.</dt> 
<dd>select &quot;Sound, video and game controllers</dd> 
<dt>8.</dt> 
<dd>select &quot;Audio codecs</dd> 
<dt>9.</dt> 
<dd>select &quot;windows\system32&quot; directory and file &quot;mmdriver.inf</dd> 
<dt>10.</dt> 
<dd>if You will be asked for file msgsm32.acm, it should unpacked from Windows CD</dd> 
<dt>11.</dt> 
<dd>now You can be asked if want to install unsigned driver (YES), about select codec configuration (select what you want) and rebotting PC (make it)</dd>
</dl>
<dl> 
<dt><b>nokiamakecamerashoot</b></dt> 

</dl><dl> 
<dt><b>nokianetmonitor test</b></dt> 
<dd>Takes output or set netmonitor for Nokia DCT3 phones. <p><b>See also:</b></p> </dd>
</dl> <p>For more info about this option, please visit Marcin's page &lt;http://www.mwiacek.com/&gt; and read netmonitor manual there.</p><p><b>Note:</b></p> <p>test <b>243</b> enables all tests (after using command <b>gammu nokianetmonitor 243</b> in some phones like 6210 or 9210 have to reboot them to see netmonitor menu)</p><dl> 
<dt><b>nokianetmonitor36</b></dt> 
<dd>Reset counters from netmonitor test 36 in Nokia DCT3 phones. <p><b>See also:</b></p> </dd>
</dl> <p>For more info about this option, please visit Marcin's page &lt;http://www.mwiacek.com/&gt; and read netmonitor manual there.</p><dl> 
<dt><b>nokiasecuritycode</b></dt> 
<dd>Get/reset to &quot;12345&quot; security code</dd>
</dl><dl> 
<dt><b>nokiaselftests</b></dt> 
<dd>Perform tests for Nokia DCT3 phones. <p><b>Note:</b></p> </dd>
</dl> <p>EEPROM test can show an error when your phone has an EEPROM in flash (like 82xx/7110/62xx/33xx). The clock test will show an error when the phone doesn't have an internal battery for the clock (like 3xxx).</p><dl> 
<dt><b>nokiasetlights keypad|display|torch on|off</b></dt> 

</dl><dl> 
<dt><b>nokiasetoperatorname [networkcode name]</b></dt> 

</dl><dl> 
<dt><b>nokiasetphonemenus</b></dt> 
<dd>Enable all (?) possible menus for DCT3 Nokia phones:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>ALS (Alternative Line Service) option menu</dd> 
<dt>2.</dt> 
<dd>vibra menu for 3210</dd> 
<dt>3.</dt> 
<dd>3315 features in 3310 5.45 and higher</dd> 
<dt>4.</dt> 
<dd>two additional games (React and Logic) for 3210 5.31 and higher</dd> 
<dt>5.</dt> 
<dd>WellMate menu for 6150</dd> 
<dt>6.</dt> 
<dd>NetMonitor</dd>
</dl>
<p>and for DCT4:</p> <dl> 
<dt>1.</dt> 
<dd>ALS (Alternative Line Service) option menu</dd> 
<dt>2.</dt> 
<dd>Bluetooth, WAP bookmarks and settings menu, ... (6310i)</dd> 
<dt>3.</dt> 
<dd>GPRS Always Online</dd> 
<dt>4.</dt> 
<dd>and others...</dd>
</dl>
<dl> 
<dt><b>nokiasetvibralevel level</b></dt> 
<dd>Set vibra power to &quot;level&quot; (given in percent)</dd>
</dl><dl> 
<dt><b>nokiatuneradio</b></dt> 

</dl><dl> 
<dt><b>nokiavibratest</b></dt> 

</dl><h3>Siemens specific commands</h3> <dl> 
<dt><b>siemensnetmonact netmon_type</b></dt> 
<dd>Enables network monitor in Siemens phone. Currently known values for type are 1 for full and 2 for simple mode.</dd>
</dl><dl> 
<dt><b>siemensnetmonitor test</b></dt> 

</dl><dl> 
<dt><b>siemenssatnetmon</b></dt> 

</dl><h3>Network commands</h3> <dl> 
<dt><b>getgprspoint start [stop]</b></dt> 

</dl><dl> 
<dt><b>listnetworks [country]</b></dt> 
<dd>Show names/codes of GSM networks known for Gammu</dd>
</dl><dl> 
<dt><b>networkinfo</b></dt> 
<dd>Show information about network status from the phone.</dd>
</dl><dl> 
<dt><b>setautonetworklogin</b></dt> 

</dl><h3>WAP settings and bookmarks commands</h3> <dl> 
<dt><b>deletewapbookmark start [stop]</b></dt> 
<dd>Delete WAP bookmarks from phone. <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>getchatsettings start [stop]</b></dt> 

</dl><dl> 
<dt><b>getsyncmlsettings start [stop]</b></dt> 

</dl><dl> 
<dt><b>getwapbookmark start [stop]</b></dt> 
<dd>Get WAP bookmarks from phone. <p>Locations are numerated from 1.</p> </dd>
</dl><dl> 
<dt><b>getwapsettings start [stop]</b></dt> 
<dd>Get WAP settings from phone. <p>Locations are numerated from 1.</p> </dd>
</dl><h3>MMS and MMS settings commands</h3> <dl> 
<dt><b>getallmms [-save]</b></dt> 

</dl><dl> 
<dt><b>geteachmms [-save]</b></dt> 

</dl><dl> 
<dt><b>getmmsfolders</b></dt> 

</dl><dl> 
<dt><b>getmmssettings start [stop]</b></dt> 

</dl><dl> 
<dt><b>readmmsfile file [-save]</b></dt> 

</dl><h3>FM radio commands</h3> <dl> 
<dt><b>getfmstation start [stop]</b></dt> 
<dd>Show info about FM stations in phone</dd>
</dl><h3>Phone settings commands</h3> <dl> 
<dt><b>getcalendarsettings</b></dt> 
<dd>Displays calendar settings like first day of week or automatic deleting of old entries.</dd>
</dl><dl> 
<dt><b>getprofile start [stop]</b></dt> 

</dl><dl> 
<dt><b>resetphonesettings PHONE|DEV|UIF|ALL|FACTORY</b></dt> 
<dd> <p><b>Warning:</b></p> </dd>
</dl> <p>This will delete user data, be careful.</p><p>Reset phone settings.</p> <dl> 
<dt><b><b>PHONE</b></b></dt> 
<dd>Clear phone settings.</dd> 
<dt><b><b>DEV</b></b></dt> 
<dd>Clear device settings.</dd> 
<dt><b><b>ALL</b></b></dt> 
<dd>Clear user settings.</dd>
</dl> <ul> <li>removes or set logos to default</li> <li>set default phonebook and other menu settings</li> <li>clear T9 words,</li> <li>clear call register info</li> <li>set default profiles settings</li> <li>clear user ringtones</li>
</ul>
<dl> 
<dt><b><b>UIF</b></b></dt> 
<dd>Clear user settings and disables hidden menus.</dd>
</dl> <ul> <li>changes like after <b>ALL</b></li> <li>disables netmon and PPS (all &quot;hidden&quot; menus)</li>
</ul>
<dl> 
<dt><b><b>FACTORY</b></b></dt> 
<dd>Reset to factory defaults.</dd>
</dl> <ul> <li>changes like after <b>UIF</b></li> <li>clear date/time</li>
</ul>
<h3>Dumps decoding commands</h3>
<p><b>Note:</b></p> <p>These commands are available only if Gammu was compiled with debugging options.</p><dl> 
<dt><b>decodebinarydump file [phonemodel]</b></dt> 
<dd>Decodes a dump made by Gammu with <b>LogFormat</b> set to <b>binary</b>.</dd>
</dl><dl> 
<dt><b>decodesniff MBUS2|IRDA file [phonemodel]</b></dt> 
<dd>Allows one to decode sniffs. See Discovering protocol for more details.</dd>
</dl><h3>Other commands</h3> <dl> 
<dt><b>entersecuritycode PIN|PUK|PIN2|PUK2|PHONE|NETWORK code|- [newpin|-]</b></dt> 
<dd>Allow one to enter security code from PC. When code is <b>-</b>, it is read from stdin. <p>In case entering PUK, some phones require you to set new PIN as well.</p> </dd>
</dl><dl> 
<dt><b>presskeysequence mMnNpPuUdD+-123456789*0#gGrR&lt;&gt;[]hHcCjJfFoOmMdD@</b></dt> 
<dd>Press specified key sequence on phone keyboard</dd>
</dl> <dl> 
<dt><b><b>mM</b></b></dt> 
<dd>Menu</dd> 
<dt><b><b>nN</b></b></dt> 
<dd>Names key</dd> 
<dt><b><b>pP</b></b></dt> 
<dd>Power</dd> 
<dt><b><b>uU</b></b></dt> 
<dd>Up</dd> 
<dt><b><b>dD</b></b></dt> 
<dd>Down</dd> 
<dt><b><b>+-</b></b></dt> 
<dd>+-</dd> 
<dt><b><b>gG</b></b></dt> 
<dd>Green</dd> 
<dt><b><b>rR</b></b></dt> 
<dd>Red</dd> 
<dt><b><b>123456789*0#</b></b></dt> 
<dd>numeric keyboard</dd>
</dl>
<dl> 
<dt><b>reset SOFT|HARD</b></dt> 
<dd>Make phone reset:</dd>
</dl> <dl> 
<dt><b><b>SOFT</b></b></dt> 
<dd>without asking for PIN</dd> 
<dt><b><b>HARD</b></b></dt> 
<dd>with asking for PIN</dd>
</dl>
<p><b>Note:</b></p> <p>Some phones will ask for PIN even with <b>SOFT</b> option.</p><p><b>Warning:</b></p> <p>Some phones will reset user data on <b>HARD</b> reset.</p><dl> 
<dt><b>setpower ON|OFF</b></dt> 
<dd>Added in version 1.33.90.  <p>Turns off or on the phone.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This is usually required for built in modules in notebooks.</p><dl> 
<dt><b>screenshot filename</b></dt> 
<dd>Captures phone screenshot and saves it as filename. The extension is automatically appended to filename based on what data phone provides.</dd>
</dl><h3>Batch mode commands</h3> <dl> 
<dt><b>batch [file]</b></dt> 
<dd>Starts Gammu in a batch mode. In this mode you can issue several commands each on one line. Lines starting with # are treated as a comments. <p>By default, commands are read from standard input, but you can optionally specify a file from where they would be read (special case <b>-</b> means standard input).</p> </dd>
</dl><h3>Configuration commands</h3> <dl> 
<dt><b>searchphone [-debug]</b></dt> 
<dd>Attempts to search for a connected phone. <p><b>Warning:</b></p> </dd>
</dl> <p>Please note that this can take a very long time, but in case you have no clue how to configure phone connection, this is a convenient way to find working setup for Gammu.</p><dl> 
<dt><b>install [-minimal]</b></dt> 
<dd>Installs applet for currently configured connection to the phone. <p>You can configure search path for installation files by <b>DataPath</b>.</p> <p>The -minimal parameter forces installation of applet only without possible support libraries, this can be useful for updates.</p> </dd>
</dl><h3>Gammu information commands</h3> <dl> 
<dt><b>checkversion [STABLE]</b></dt> 
<dd>Checks whether there is newer Gammu version available online (if Gammu has been compiled with CURL). If you pass additional parameter <b>STABLE</b>, only stable versions will be checked.</dd>
</dl><dl> 
<dt><b>features</b></dt> 
<dd>Print information about compiled in features.</dd>
</dl><dl> 
<dt><b>help [topic]</b></dt> 
<dd>Print help. By default general help is printed, but you can also specify a help category to get more detailed help on some topic.</dd>
</dl><dl> 
<dt><b>version</b></dt> 
<dd>Print version information and license.</dd>
</dl><h2>RETURN VALUES</h2>
<p>gammu returns 0 on success. In case of failure non zero code is returned.</p> <dl> 
<dt><b>1</b></dt> 
<dd>Out of memory or other critical error.</dd> 
<dt><b>2</b></dt> 
<dd>Invalid command line parameters.</dd> 
<dt><b>3</b></dt> 
<dd>Failed to open file specified on command line.</dd> 
<dt><b>4</b></dt> 
<dd>Program was interrupted.</dd> 
<dt><b>98</b></dt> 
<dd>Gammu library version mismatch.</dd> 
<dt><b>99</b></dt> 
<dd>Functionality has been moved. For example to gammu-smsd.</dd>
</dl><p>Errors codes greater than 100 map to the GSM_Error values increased by 100:</p> <dl> 
<dt><b>101</b></dt> 
<dd>No error.</dd> 
<dt><b>102</b></dt> 
<dd>Error opening device. Unknown, busy or no permissions.</dd> 
<dt><b>103</b></dt> 
<dd>Error opening device, it is locked.</dd> 
<dt><b>104</b></dt> 
<dd>Error opening device, it doesn't exist.</dd> 
<dt><b>105</b></dt> 
<dd>Error opening device, it is already opened by other application.</dd> 
<dt><b>106</b></dt> 
<dd>Error opening device, you don't have permissions.</dd> 
<dt><b>107</b></dt> 
<dd>Error opening device. No required driver in operating system.</dd> 
<dt><b>108</b></dt> 
<dd>Error opening device. Some hardware not connected/wrongly configured.</dd> 
<dt><b>109</b></dt> 
<dd>Error setting device DTR or RTS.</dd> 
<dt><b>110</b></dt> 
<dd>Error setting device speed. Maybe speed not supported.</dd> 
<dt><b>111</b></dt> 
<dd>Error writing to the device.</dd> 
<dt><b>112</b></dt> 
<dd>Error during reading from the device.</dd> 
<dt><b>113</b></dt> 
<dd>Can't set parity on the device.</dd> 
<dt><b>114</b></dt> 
<dd>No response in specified timeout. Probably phone not connected.</dd> 
<dt><b>115</b></dt> 
<dd>Frame not requested right now. See &lt;&lt;https://wammu.eu/support/bugs/&gt;&gt; for information how to report it.</dd> 
<dt><b>116</b></dt> 
<dd>Unknown response from phone. See &lt;&lt;https://wammu.eu/support/bugs/&gt;&gt; for information how to report it.</dd> 
<dt><b>117</b></dt> 
<dd>Unknown frame. See &lt;&lt;https://wammu.eu/support/bugs/&gt;&gt; for information how to report it.</dd> 
<dt><b>118</b></dt> 
<dd>Unknown connection type string. Check config file.</dd> 
<dt><b>119</b></dt> 
<dd>Unknown model type string. Check config file.</dd> 
<dt><b>120</b></dt> 
<dd>Some functions not available for your system (disabled in config or not implemented).</dd> 
<dt><b>121</b></dt> 
<dd>Function not supported by phone.</dd> 
<dt><b>122</b></dt> 
<dd>Empty entry.</dd> 
<dt><b>123</b></dt> 
<dd>Security error. Maybe no PIN?</dd> 
<dt><b>124</b></dt> 
<dd>Invalid location. Maybe too high?</dd> 
<dt><b>125</b></dt> 
<dd>Functionality not implemented. You are welcome to help authors with it.</dd> 
<dt><b>126</b></dt> 
<dd>Memory full.</dd> 
<dt><b>127</b></dt> 
<dd>Unknown error.</dd> 
<dt><b>128</b></dt> 
<dd>Can not open specified file.</dd> 
<dt><b>129</b></dt> 
<dd>More memory required...</dd> 
<dt><b>130</b></dt> 
<dd>Operation not allowed by phone.</dd> 
<dt><b>131</b></dt> 
<dd>No SMSC number given. Provide it manually or use the one configured in phone.</dd> 
<dt><b>132</b></dt> 
<dd>You're inside phone menu (maybe editing?). Leave it and try again.</dd> 
<dt><b>133</b></dt> 
<dd>Phone is not connected.</dd> 
<dt><b>134</b></dt> 
<dd>Function is currently being implemented. If you want to help, please contact authors.</dd> 
<dt><b>135</b></dt> 
<dd>Phone is disabled and connected to charger.</dd> 
<dt><b>136</b></dt> 
<dd>File format not supported by Gammu.</dd> 
<dt><b>137</b></dt> 
<dd>Nobody is perfect, some bug appeared in protocol implementation. Please contact authors.</dd> 
<dt><b>138</b></dt> 
<dd>Transfer was canceled by phone, maybe you pressed cancel on phone.</dd> 
<dt><b>139</b></dt> 
<dd>Phone module need to send another answer frame.</dd> 
<dt><b>140</b></dt> 
<dd>Current connection type doesn't support called function.</dd> 
<dt><b>141</b></dt> 
<dd>CRC error.</dd> 
<dt><b>142</b></dt> 
<dd>Invalid date or time specified.</dd> 
<dt><b>143</b></dt> 
<dd>Phone memory error, maybe it is read only.</dd> 
<dt><b>144</b></dt> 
<dd>Invalid data given to phone.</dd> 
<dt><b>145</b></dt> 
<dd>File with specified name already exists.</dd> 
<dt><b>146</b></dt> 
<dd>File with specified name doesn't exist.</dd> 
<dt><b>147</b></dt> 
<dd>You have to give folder name and not file name.</dd> 
<dt><b>148</b></dt> 
<dd>You have to give file name and not folder name.</dd> 
<dt><b>149</b></dt> 
<dd>Can not access SIM card.</dd> 
<dt><b>150</b></dt> 
<dd>Wrong GNAPPLET version in phone. Use version from currently used Gammu.</dd> 
<dt><b>151</b></dt> 
<dd>Only part of folder has been listed.</dd> 
<dt><b>152</b></dt> 
<dd>Folder must be empty.</dd> 
<dt><b>153</b></dt> 
<dd>Data were converted.</dd> 
<dt><b>154</b></dt> 
<dd>Gammu is not configured.</dd> 
<dt><b>155</b></dt> 
<dd>Wrong folder used.</dd> 
<dt><b>156</b></dt> 
<dd>Internal phone error.</dd> 
<dt><b>157</b></dt> 
<dd>Error writing file to disk.</dd> 
<dt><b>158</b></dt> 
<dd>No such section exists.</dd> 
<dt><b>159</b></dt> 
<dd>Using default values.</dd> 
<dt><b>160</b></dt> 
<dd>Corrupted data returned by phone.</dd> 
<dt><b>161</b></dt> 
<dd>Bad feature string in configuration.</dd> 
<dt><b>162</b></dt> 
<dd>Desired functionality has been disabled on compile time.</dd> 
<dt><b>163</b></dt> 
<dd>Bluetooth configuration requires channel option.</dd> 
<dt><b>164</b></dt> 
<dd>Service is not running.</dd> 
<dt><b>165</b></dt> 
<dd>Service configuration is missing.</dd> 
<dt><b>166</b></dt> 
<dd>Command rejected because device was busy. Wait and restart.</dd> 
<dt><b>167</b></dt> 
<dd>Could not connect to the server.</dd> 
<dt><b>168</b></dt> 
<dd>Could not resolve the host name.</dd> 
<dt><b>169</b></dt> 
<dd>Failed to get SMSC number from phone.</dd> 
<dt><b>170</b></dt> 
<dd>Operation aborted.</dd> 
<dt><b>171</b></dt> 
<dd>Installation data not found, please consult debug log and/or documentation for more details.</dd> 
<dt><b>172</b></dt> 
<dd>Entry is read only.</dd>
</dl><h2>EXAMPLES</h2> <h3>Configuration</h3>
<p>To check it out, you need to have configuration file for gammu, see Gammu Configuration File for more details about it.</p> <h3>Sending messages</h3>
<p><b>Note:</b></p> <p>All messages below are sent to number 123456, replace it with proper destination.</p><p>Send text message up to standard 160 chars:</p> 
<pre>echo &quot;All your base are belong to us&quot; | gammu sendsms TEXT 123456
</pre>
<p>or</p> 
<pre>gammu sendsms TEXT 123456 -text &quot;All your base are belong to us&quot;
</pre>
<p>Send long text message:</p> 
<pre>echo &quot;All your base are belong to us&quot; | gammu sendsms TEXT 123456 -len 400
</pre>
<p>or</p> 
<pre>gammu sendsms TEXT 123456 -len 400 -text &quot;All your base are belong to us&quot;
</pre>
<p>or</p> 
<pre>gammu sendsms EMS 123456 -text &quot;All your base are belong to us&quot;
</pre>
<p>Send some funky message with predefined sound and animation from 2 bitmaps:</p> 
<pre>gammu sendsms EMS 123456 -text &quot;Greetings&quot; -defsound 1 -text &quot;from Gammu -tone10 axelf.txt -animation 2 file1.bmp file2.bmp
</pre>
<p>Send protected message with ringtone:</p> 
<pre>gammu sendsms EMS 123456 -protected 2 -variablebitmaplong ala.bmp -toneSElong axelf.txt -toneSE ring.txt
</pre>
<h3>Retrieving USSD replies</h3>
<p>For example for retrieving prepaid card status or retrieving various network info:</p> 
<pre>gammu getussd '#555#'
</pre>
<h3>Uploading files to Nokia</h3>
<p>Add Alien to applications in your phone (you need to have files Alien.JAD and Alien.JAR in current directory):</p> 
<pre>gammu nokiaaddfile APPLICATION Alien
</pre>
<p>Add file.mid to ringtones folder:</p> 
<pre>gammu nokiaaddfile TONES file.mid
</pre>
<h3>Setting operator logo</h3>
<p>Set logo for network <b>230 03</b> (Vodafone CZ):</p> 
<pre>gammu setbitmap OPERATOR ala.bmp &quot;230 03&quot;
</pre>
<h3>Converting file formats</h3>
<p>The formats conversion can done using <b>gammu savefile</b> or <b>gammu convertbackup</b> commands.</p>
<p>Convert single entry (at position 260) from Backup Format to vCalendar:</p> 
<pre>gammu savefile CALENDAR output.vcs myCalendar.backup 260
</pre>
<p>Convert first phonebook entry from Backup Format to vCard:</p> 
<pre>gammu savefile VCARD21 output.vcf phone.backup ME 1
</pre>
<p>Convert all contacts from backup to vCard:</p> 
<pre>gammu convertbackup phone.backup output.vcf
</pre>
<h3>Reporting bugs</h3>
<p>There are definitely many bugs, reporting to author is welcome. Please include some useful information when sending bug reports (especially debug logs, operating system, it's version and phone information are needed).</p>
<p>To generate debug log, enable it in Gammu Configuration File:</p> 
<pre>[gammu]
YOUR CONNECTION SETTINGS
logfile = /tmp/gammu.log
logformat = textall
</pre>
<p>Alternatively you can specify logging on command line:</p> 
<pre>gammu -d textall -f /tmp/gammu.log ...
</pre>
<p>With this settings, Gammu generates /tmp/gammu.log on each connection to phone and stores dump of communication there. You can also find some hints for improving support for your phone in this log.</p>
<p>See &lt;&lt;https://wammu.eu/support/bugs/&gt;&gt; for more information on reporting bugs.</p>
<p>Please report bugs to Gammu bug tracker &lt;https://github.com/gammu/gammu/issues&gt;.</p> <h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
