---

title: "gnokii(1)"
name: "gnokii"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnokii/"
description: "gnokii – tool suite for mobile phones"
---

<p>gnokii – tool suite for mobile phones</p> <h2>SYNOPSIS</h2>
<pre><code>gnokii [CONFIG OPTIONS] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnokii</b> is a multiple systems tool suite and driver for mobile phones.</p>
<p><b>gnokii</b> supports the AT protocol defined by the GSM standard (with workarounds for some vendor's quirks), some proprietary protocols of Nokia phones (the so called FBUS and FBUS2) and SIM cards in PC/SC compatible Smart Card readers. Limited support for the older and slow Nokia MBUS protocol is also available.</p>
<p>You can assume that your phone will work with <b>gnokii</b> when using the AT protocol, however some phones implement only a subset of the protocol and in those cases you will get very limited functionality. The recommended model setting for your config file are: <br/> - model = series40, if you have a fairly recent Nokia phone except Symbian phones prior to Series60 3rd Edition <br/> - model = gnapplet, if you have a Nokia Symbian Series60 prior to 3rd Edition phone <br/> - model = AT, for all other phones of any brand <br/> - if you have some older Nokia phone that doesn't work with model = series40 you may try using its brand name, eg. for Nokia 6210 use <i>model = 6210</i>.</p>
<p>The recommended connection and port settings for your config file are: <br/> - connection = bluetooth and port = phone address, for Bluetooth connections <br/> - connection = dku2libusb and port = 1, for most Nokia USB cables <br/> - connection = serial and port = /dev/..., for all other cables</p>
<p>See also the sample gnokiirc for a description of all configuration parameters and our &lt;http://wiki.gnokii.org/index.php/Config&gt; for configurations known to work.</p>
<p>Symbian series60 3rd edition and later (most Nokia N and E series) are not supported by the gnapplet driver due to changes in Symbian API. For now you can get some functionality using the AT driver (with all connection types supported by the phone) or using the series40 driver (only with connection = dku2libusb).</p>
<p>Please note that currently there are Nokia models with almost the same names as the old ones, like 6110c vs 6110 or 3110c vs 3110. They are completly incompatible. DO NOT use <i>model = 6110</i> or <i>model = 3110</i> setting for them, use <i>model = series40</i> instead.</p>
 <h2>CONFIG OPTIONS</h2>
<dl> 
<dt><b>--config <i>filename</i></b></dt> 
<dd>reads configuration from <i>filename</i> instead of trying default locations. Normally gnokii looks for config file in <i>$XDG_CONFIG_HOME/gnokii/config</i> (which is usually <i>$HOME/.config/gnokii/config</i>), <i>$HOME/.gnokiirc</i> (legacy), <i>$XDG_CONFIG_DIRS/gnokii/config</i> (which is usually <i>/etc/xdg/gnokii/config</i>) and <i>/etc/gnokiirc</i> (legacy).</dd> 
<dt><b>--phone <i>name</i></b></dt> 
<dd>usees parameters from the given phone section of your config file. A phone section named 'foo' starts with [phone_foo] and is used as --phone foo  </dd>
</dl> <h2>OPTIONS</h2>
<p>The options that are recognized by <b>gnokii</b> can be divided into several different groups.</p>
 <h3>GENERAL</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>displays usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>displays version and copyright information.</dd> 
<dt><b>--monitor [<i>delay</i>|<i>once</i>]</b></dt> 
<dd>continually updates phone status to stderr. Optional <i>delay</i> parameter sets the refresh interval to <i>delay</i> seconds. Default is 1. <i>once</i> means the output will be printed only once.</dd> 
<dt><b>--shell</b></dt> 
<dd>runs interactive session that will allow to run sequent gnokii commands without a need to reconnect for the sequent commands.  </dd>
</dl> <h3>DIALING</h3>
<dl> 
<dt><b>--getspeeddial <i>location</i></b></dt> 
<dd>reads speed dial from the specified location.</dd> 
<dt><b>--setspeeddial <i>number</i> <i>memory_type</i> <i>location</i></b></dt> 
<dd>specify speed dial. <i>location</i> number 1 is usually reserved for voice mailbox number and it is unavailable as speed dial.</dd> 
<dt><b>--dialvoice <i>number</i></b></dt> 
<dd>initiate voice call. On success print the <i>callid</i> identifier to be used with the --hangup command. The --monitor command can be used to show the <i>callid</i>. <p>With <i>model = AT</i> direct dialing from phonebooks is supported with careful use of shell quoting, for example: <br/> gnokii --dialvoice &quot;&gt;SM42&quot; # dial the number in location 42 of SM memory <br/> gnokii --dialvoice '&gt;&quot;Home&quot;' # dial the number if string matches exactly a contact name (note the use of single and double quotes)</p> </dd> 
<dt><b>--senddtmf <i>string</i></b></dt> 
<dd>send DTMF sequence.</dd> 
<dt><b>--answercall<i> </i><i>callid</i><i></i></b></dt> 
<dd>answer an incoming call. <i>callid</i> is a small integer number used to identify one of the incoming calls. The --monitor command can be used to show the <i>callid</i>.</dd> 
<dt><b>--hangup<i> </i><i>callid</i><i></i></b></dt> 
<dd>hangup an incoming call or an already established call. <i>callid</i> is a small integer number used to identify one of the incoming calls. If you initiated the call with --dialvoice this is the number printed by that command. The --monitor command can be used to show the <i>callid</i>.</dd> 
<dt><b>--divert {--op|-o} {register|enable|query|disable|erasure} {--type|-t} {all|busy|noans|outofreach|notavail} {--call|-c} {all|voice|fax|data} [{--timeout|-m} <i>time_in_seconds</i>] [{--number|-n} <i>number</i>]</b></dt> 
<dd>Manage call diverting/forwarding. <p><b>--op</b> specifies one of the operations: <b>register enable query disable erasure</b></p> <p><b>--type</b> specifies one of the event types: <b>busy noans outofreach notavail unconditional all</b></p> <p><b>--call</b> specifies one of the call types: <b>voice fax data all</b></p> <p><b>--timeout</b> is the number of seconds an incoming call will ring before being forwarded to the registered number (use with --type noans)</p> <p><b>--number</b> is the phone number to which calls are to be forwarded</p>  </dd>
</dl> <h3>PHONE SETTINGS</h3>
<dl> 
<dt><b>--getdisplaystatus</b></dt> 
<dd>shows what icons are displayed.</dd> 
<dt><b>--displayoutput</b></dt> 
<dd>show texts displayed in phone's screen.</dd> 
<dt><b>--getprofile [<i>number</i>]</b></dt> 
<dd>show settings for selected(all) profile(s).</dd> 
<dt><b>--setprofile</b></dt> 
<dd>sets settings for selected(all) profile(s).</dd> 
<dt><b>--getactiveprofile</b></dt> 
<dd>reads the active profile.</dd> 
<dt><b>--setactiveprofile <i>profile_no</i></b></dt> 
<dd>sets active profile to the profile number <i>profile_no</i>.</dd> 
<dt><b>--netmonitor {<i>reset</i>|<i>off</i>|<i>field</i>|<i>devel</i>|<i>next</i>|<i>nr</i>}</b></dt> 
<dd>setting/querying netmonitor mode.</dd> 
<dt><b>--reset [<i>soft</i>|<i>hard</i>]</b></dt> 
<dd>resets the phone. By default a <i>soft</i> reset is performed. Depending on phone, the <i>hard</i> option also deletes everything in the internal memory and restores the factory settings.  </dd>
</dl> <h3>TODO</h3>
<dl> 
<dt><b>--gettodo <i>start_number</i> [<i>end_number</i>|<i>end</i>] [-v|--vCal]</b></dt> 
<dd>get the notes with numbers from <i>start_number</i> to <i>end_number</i> from ToDo list. <i>end</i> is a keyword that denotes 'everything till the end'. <p>-v | --vCal - output in vCalendar 1.0 format</p> </dd> 
<dt><b>--writetodo <i>vcalfile</i> <i>start_number</i> [<i>end_number</i>|<i>end</i>]</b></dt> 
<dd>write the notes with numbers from <i>start_number</i> to <i>end_number</i> from vCalendar file <i>vcalfile</i> to ToDo list. More than one note a time can be saved. <i>end</i> is a keyword that denotes 'everything till the end'. <p>number - location of the note in the vCalendar file</p> </dd> 
<dt><b>--deletealltodos</b></dt> 
<dd>delete all notes from the ToDo list.  </dd>
</dl> <h3>CALENDAR</h3>
<dl> 
<dt><b>--getcalendarnote <i>start_number</i> [<i>end_number</i>|<i>end</i>] [-v|--vCal]</b></dt> 
<dd>get the notes with numbers from <i>start_number</i> to <i>end_number</i> from calendar. <i>end</i> is a keyword that denotes 'everything till the end'. <p>-v | --vCal - output in vCalendar 1.0 format</p> </dd> 
<dt><b>--writecalendarnote <i>vcalfile</i> <i>start_number</i> [<i>end_number</i>|<i>end]</i></b></dt> 
<dd>write the notes with numbers from <i>start_number</i> to <i>end_number</i> from vCalendar file <i>vcalfile</i> to a phone calendar. More than one note a time can be saved. <i>end</i> is a keyword that denotes 'everything till the end'. <p>number - location of the note in the vCalendar file</p> </dd> 
<dt><b>--deletecalendarnote <i>start_number</i> [<i>end_number</i>|<i>end</i>]</b></dt> 
<dd>delete the notes with numbers from <i>start_number</i> to <i>end_number</i> from calendar. <i>end</i> is a keyword that denotes 'everything till the end'.  </dd>
</dl> <h3>SMS</h3>
<dl> 
<dt><b>--getsms <i>memory_type</i> <i>start</i> [<i>end</i>] [-f|--file <i>file</i>] [-F|--force-file <i>file</i>] [-a|--append-file <i>file</i>] [-d|--delete]</b></dt> 
<dd>gets SMS messages from specified <i>memory type</i> starting at entry <i>start</i> and ending at <i>end</i> and print them to stdout by default. <i>end</i> can be a number or the string 'end'. If <i>end</i> is not specified only one location - <i>start</i> is read.</dd> 
 
<dd>For the <i>memory types</i> you usually use <i>IN</i> (Inbox) and <i>OU</i> (Outbox) for Nokias and <i>SM</i> (SIM card) and <i>ME</i> (phone memory) for other brands, except for modern Motorolas that prefer <i>MT</i> (combined SIM and phone memory); in any case the <b>--showsmsfolderstatus</b> command shows the list of <i>memory types</i> available in your phone with their descriptions and message counts (each part of multipart messages is counted separately).</dd> 
 
<dd>-f | --file <i>file</i> - save messages to <i>file</i> in mbox format. If <i>file</i> already exists, user is prompted whether to overwrite it</dd> 
 
<dd>-F | --force-file <i>file</i> - save messages to <i>file</i> in mbox format. If <i>file</i> already exists, it is overwritten without asking</dd> 
 
<dd>-a | --append-file <i>file</i> - save messages to <i>file</i> in mbox format. If <i>file</i> already exists, messages are added to the end</dd> 
 
<dd>-d | --delete - delete message after reading.</dd> 
<dt><b>--deletesms <i>memory_type</i> <i>start</i> [<i>end</i>]</b></dt> 
<dd>deletes SMS messages from specified <i>memory type</i> starting at entry <i>start</i> and ending at <i>end</i>. If <i>end</i><i> is not specified only one location - </i><i>start</i> is deleted.</dd> 
<dt><b>--sendsms <i>destination</i> [--smsc <i>message_center_number</i> | --smscno <i>message_center_index</i>] [-r|--report] [-8|--8bit] [-C|--class <i>n</i>] [-v|--validity <i>n</i>] [-i|--imelody] [-a|--animation <i>file;file;file;file</i>] [-o|--concat <i>this;total;serial</i>] [-w|--wappush <i>url</i>]</b></dt> 
<dd>sends an SMS message to <i>destination</i> via <i>message_center_number</i> or SMSC number taken from phone memory from address <i>message_center_index</i>. If this argument is omitted SMSC number is taken from phone memory from location 1. Message text is taken from STDIN. Meaning of other optional parameters: <p>-r | --report - request for delivery report</p> <p>-8 | --8bit - set 8bit coding</p> <p>-C | --class <i>n</i> - Class Message <i>n</i>, where <i>n</i> can be 0..3</p> <p>-v | --validity <i>n</i> - validity in minutes</p> <p>-i | --imelody - send iMelody within SMS</p> <p>-a | --animation <i>file;file;file;file</i> - send animation message</p> <p>-o | --concat <i>this;total;serial</i> - send <i>this</i> part of all <i>total</i> parts identified by <i>serial</i></p> <p>-w | --wappush <i>url</i> - send wappush to the given <i>url</i></p> </dd> 
<dt>Sample usage:</dt> 
<dd>echo &quot;This is a test message&quot; | gnokii --sendsms +48501123456 -r  </dd> 
<dt><b>--savesms [--sender <i>from</i>] [--smsc <i>message_center_number</i> | --smscno <i>message_center_index</i>] [--folder <i>folder_id</i>] [--location <i>number</i>] [--sent | --read] [--deliver] [--datetime <i>YYMMDDHHMMSS</i>]</b></dt> 
<dd>saves SMS messages to phone. Messages are read from STDIN. You can specify the following optional arguments: <p>--sender - set the sender number (only <i>--deliver</i>)</p> <p>--smsc <i>message_center_number</i> - set the SMSC number (only <i>--deliver</i>)</p> <p>--smscno <i>message_center_index</i> - SMSC number taken from phone memory from address <i>message_center_index</i> (only <i>--deliver</i>)</p> <p>--folder <i>folder_id</i> - folder ID where to save the SMS to (only valid for newer phones, i.e. 6210/6510 series). For legal values see <i>--getsms</i>.</p> <p>--location <i>number</i> - save the message to location <i>number</i></p> <p>--sent | --read - mark the message saved/read depending on <i>--deliver</i></p> <p>--deliver - set the message type to SMS_Deliver</p> <p>--datetime <i>YYMMDDHHMMSS</i> - sets datetime of delivery, i.e. 031123185713 would set message delivery time to 23rd November 2003, 6:57:13 PM</p>  </dd> 
<dt><b>--getsmsc [<i>start_number</i> [<i>end_number</i>]] [-r|--raw]</b></dt> 
<dd>show the SMSC parameters from specified location(s) or for all locations. <p>-r | --raw - output in a format suitable for --setsmsc</p>  </dd> 
<dt><b>--setsmsc</b></dt> 
<dd>set SMSC parameters read from STDIN. See <i>--raw</i> output of <i>--getsmsc</i> for syntax.  </dd> 
<dt><b>--createsmsfolder <i>name</i></b></dt> 
<dd>create SMS folder with name <i>name</i>.  </dd> 
<dt><b>--deletesmsfolder <i>number</i></b></dt> 
<dd>delete folder # <i>number</i> of 'My Folders'.  </dd> 
<dt><b>--showsmsfolderstatus</b></dt> 
<dd>list SMS folder names with <i>memory types</i> and total number of messages available.  </dd> 
<dt><b>--smsreader</b></dt> 
<dd>keeps reading incoming SMS and saves them into the mailbox.  </dd>
</dl> <h3>MMS</h3>
<dl> 
<dt><b>--getmms <i>memory_type</i> <i>start</i> [<i>end</i>] [{--pdu|--raw} <i>file</i>] [-o|--overwrite]</b></dt> 
<dd>gets MMS messages from specified <i>memory type</i> starting at entry <i>start</i> and ending at <i>end</i>. Default output format is human readable, alternative output formats are --pdu which is the binary format of MMS as received by the phone from the network and --raw which saves the data as read from the phone. <p>When the -o or --overwrite option is used, existing files are overwritten without asking.</p>  </dd> 
<dt><b>--deletemms <i>memory_type</i> <i>start</i> [<i>end</i>]</b></dt> 
<dd>deletes MMS messages from specified <i>memory type</i> starting at entry <i>start</i> and ending at <i>end</i>. If <i>end</i><i> is not specified only one location - </i><i>start</i> is deleted.  </dd>
</dl> <h3>LOGOS</h3>
<dl> 
<dt><b>--sendlogo {caller|op|picture} <i>destination</i> <i>logofile</i> [<i>network_code</i>]</b></dt> 
<dd>send the <i>logofile</i> to <i>destination</i> as operator or CLI logo.</dd> 
<dt><b>--setlogo op [<i>logofile</i> [<i>network_code</i>]]</b></dt> 
 
<dt><b>--setlogo startup [<i>logofile</i>]</b></dt> 
 
<dt><b>--setlogo caller [<i>logofile</i> [<i>caller_group_number</i> [<i>group_name</i>]]]</b></dt> 
<dd>set or clear operator, startup or caller logo.</dd> 
<dt><b>--setlogo {dealer|text} [<i>text</i>]</b></dt> 
<dd>set or clear welcome note.</dd> 
<dt><b>--getlogo op [<i>logofile</i> [<i>network_code</i>]]</b></dt> 
 
<dt><b>--getlogo startup [<i>logofile</i> [<i>network_code</i>]]</b></dt> 
 
<dt><b>--getlogo caller [<i>caller_group_number</i> [<i>logofile</i> [<i>network_code</i>]]]</b></dt> 
<dd>get operator, startup or caller logo.</dd> 
<dt><b>--getlogo {dealer|text}</b></dt> 
<dd>get welcome note.</dd> 
<dt><b>--viewlogo <i>logofile</i></b></dt> 
<dd>print the <i>logofile</i> as ASCII art. Formats that are automatically detected are: NOL, NGG, NSM, NLM, BMP, I61, GGP, XPM. The OTA format can be used only if the filename ends with the .otb extension.</dd>
</dl>
<p>Format of <i>network_code</i> parameter is 3 digits MCC, a space, 2 digits MNC surrounded by single or double quotes, eg. &quot;123 45&quot;.</p>
 <h3>RINGTONES</h3>
<dl> 
<dt><b>--sendringtone <i>destination</i><i> </i><i>rtttlfile</i><i></i></b></dt> 
<dd>send the <i>rtttlfile</i> to <i>destination</i> as ringtone.</dd> 
<dt><b>--setringtone <i>rtttlfile</i></b></dt> 
<dd>set the <i>rtttlfile</i> as ringtone (on 6110).  </dd>
</dl> <h3>PHONEBOOK</h3>
<dl> 
<dt><b>--getphonebook <i>memory_type</i> <i>start_number</i> [<i>end_number|end</i>] [<i>[-r|--raw]|[-v|--vcard]|[-l|--ldif]</i>]</b></dt> 
<dd>reads specified memory location from phone. If <i>end_number</i> is not specified only one location - <i>start</i> is read. If instead of <i>end_number</i> the text <i>end</i> is specified then gnokii will read from <i>start_number</i> until it encounters a non-existant location. Valid <i>memory types</i> are ME, SM, FD, ON, EN, DC, RC, MC, LD:</dd>
<dd><b>ME</b> Internal memory of the mobile equipment</dd> 
 
<dd><b>SM</b> SIM card memory</dd> 
 
<dd><b>FD</b> Fixed dial numbers</dd> 
 
<dd><b>ON</b> Own numbers</dd> 
 
<dd><b>EN</b> Emergency numbers</dd> 
 
<dd><b>DC</b> Dialled numbers</dd> 
 
<dd><b>RC</b> Received calls</dd> 
 
<dd><b>MC</b> Missed calls</dd> 
 
<dd><b>LD</b> Last dialed numbers</dd></dl>
<p>Normally you get human readable output. Please note, that it is not compatible with expected input by <i>--writephonebook</i>. You can use <i>-v</i> or <i>--vcard</i> switch to get output in vCard format or <i>-l</i> or <i>--ldif</i> switch to get output in ldif format or <i>-r</i> or <i>--raw</i> switch to get the raw output which is explained below. You can use it then with <i>--writephonebook</i>.</p>
<dl> 
<dt><b>--writephonebook [<i>-o|--overwrite] [-f|--find-free] [-m|--memory-type|--memory memory_type] [-n|--memory-location|--location number] [[-v|--vcard]|[-l|--ldif]</i>]</b></dt> 
<dd>reads data from stdin and writes to phonebook. Uses the format as provided by the output of the getphonebook command using <i>--raw</i> or <i>--vcard</i> or <i>--ldif</i>. Default is raw format (see below for details) and alternate formats are vCard and ldif. Default <i>--getphonebook</i> output format is not compatible with <i>--writephonebook</i>.</dd>
</dl>
<p>With <i>--memory-type memory_type</i> and <i>--memory-location number</i> you can set a memory type and a location if the input data doesn't specify them.</p>
<p>When the -o or --overwrite option is used, existing entries at a given location are overwritten.</p>
<p>When the -f or --find-free option is given, <b>gnokii</b> tries to find a free location. In this case, you can omit the location field in the input data.</p>
<p>The raw phonebook format is very simple. Each line represents one entry. Fields are separated by semicolons. Semicolons aren't allowed inside a field. The fields have to be in this order (the subentries are optional, ie. you can repeat all subentry field multiple times, but they have to be alltogether in the given order):</p>
<dl> 
 
<dd>name</dd> 
 
<dd>number</dd> 
 
<dd>memory_type</dd> 
 
<dd>entry_location</dd> 
 
<dd>caller_group_number</dd> 
 
<dd>subentry_type</dd> 
 
<dd>subentry_number_type</dd> 
 
<dd>subentry_id</dd> 
 
<dd>subentry_text</dd>
</dl>
<p>Possible values of <b>caller_group_number</b> and the corresponding caller groups are (these are defaults, you are able to change these manually in your phone):</p>
<dl> 
 
<dd><b>0</b> Family</dd> 
 
<dd><b>1</b> VIP</dd> 
 
<dd><b>2</b> Friends</dd> 
 
<dd><b>3</b> Colleagues</dd> 
 
<dd><b>4</b> Other</dd> 
 
<dd><b>5</b> No group</dd>
</dl>
<p>Possible subentry types are described in the <i>gnokii/common.h</i> file:</p>
<dl> 
 
<dd><b>7</b> subentry is the name</dd> 
 
<dd><b>8</b> subentry is the email address</dd> 
 
<dd><b>9</b> subentry is the postal address (snail mail)</dd> 
 
<dd><b>10</b> subentry is the note (text field)</dd> 
 
<dd><b>11</b> subentry is the number</dd> 
 
<dd><b>12</b> subentry is the ringtone</dd> 
 
<dd><b>19</b> subentry is the date (used for DC, RD, LD)</dd> 
 
<dd><b>26</b> subentry is the pointer (pointer to the other memory)</dd> 
 
<dd><b>27</b> subentry is the logo (bitmap)</dd> 
 
<dd><b>28</b> subentry is the logo switch</dd> 
 
<dd><b>30</b> subentry is the group (octect)</dd> 
 
<dd><b>44</b> subentry is the URL</dd> 
 
<dd><b>47</b> subentry is the location (octect)</dd> 
 
<dd><b>51</b> subentry is the image (file id)</dd> 
 
<dd><b>55</b> subentry is the ringtoneadv (file id or ringtone)</dd> 
 
<dd><b>56</b> subentry is the userid</dd> 
 
<dd><b>63</b> subentry is the pttaddress</dd> 
 
<dd><b>67</b> subentry is the extgroup</dd> 
 
<dd><b>69</b> subentry is the video (file id)</dd> 
 
<dd><b>70</b> subentry is the firstname</dd> 
 
<dd><b>71</b> subentry is the lastname</dd> 
 
<dd><b>74</b> subentry is the postaladdress</dd> 
 
<dd><b>75</b> subentry is the extendedaddress</dd> 
 
<dd><b>76</b> subentry is the street</dd> 
 
<dd><b>77</b> subentry is the city</dd> 
 
<dd><b>78</b> subentry is the stateprovince</dd> 
 
<dd><b>79</b> subentry is the zipcode</dd> 
 
<dd><b>50</b> subentry is the country</dd> 
 
<dd><b>82</b> subentry is the formalname</dd> 
 
<dd><b>84</b> subentry is the jobtitle</dd> 
 
<dd><b>85</b> subentry is the company</dd> 
 
<dd><b>86</b> subentry is the nickname</dd> 
 
<dd><b>87</b> subentry is the birthday</dd>
</dl>
<p>Possible subentry number types are described in the <i>gnokii/common.h</i> file:</p>
<dl> 
 
<dd><b>2</b> number is the home phone number</dd> 
 
<dd><b>3</b> number is the mobile phone number</dd> 
 
<dd><b>4</b> number is the fax number</dd> 
 
<dd><b>6</b> number is the work phone number</dd> 
 
<dd><b>10</b> number is the general number</dd>
</dl>
<p>For the subentry types that don't care about number type (as text files) this should be set to 0.</p>
<dl> 
<dt><b>--deletephonebook <i>memory_type</i> <i>start_number</i> [<i>end_number|end</i>]</b></dt> 
<dd>delete entries with <i>start_number</i> to <i>end_number</i> from the phone book in <i>memory_type</i>. <i>end</i> is a keyword that denotes 'everything till the end'.  </dd>
</dl> <h3>WAP</h3>
<dl> 
<dt><b>--getwapbookmark <i>number</i></b></dt> 
<dd>reads the specified WAP bookmark from phone</dd> 
<dt><b>--writewapbookmark <i>name</i> <i>URL</i></b></dt> 
<dd>write WAP bookmark to phone</dd> 
<dt><b>--deletewapbookmark <i>number</i></b></dt> 
<dd>delete WAP bookmark from phone</dd> 
<dt><b>--getwapsetting <i>number</i> [<i>-r|--raw</i>]</b></dt> 
<dd>read WAP setting from phone</dd> 
<dt><b>--writewapsetting</b></dt> 
<dd>reads data from stdin and writes it to phone. Hint: see syntax from <i>--getwapsetting</i> <i>-r</i> option</dd> 
<dt><b>--activatewapsetting <i>number</i></b></dt> 
<dd>activate WAP setting <i>number</i>   </dd>
</dl> <h3>DATE, TIME AND ALARM</h3>
<dl> 
<dt><b>--setdatetime [<i>YYYY</i> [<i>MM</i> [<i>DD</i> [<i>HH</i> [<i>MM</i>]]]]]</b></dt> 
<dd>set the date and the time of the phone.</dd> 
<dt><b>--getdatetime</b></dt> 
<dd>shows current date and time in the phone.</dd> 
<dt><b>--setalarm <i>HH</i> <i>MM</i></b></dt> 
<dd>set the alarm of the phone.</dd> 
<dt><b>--getalarm</b></dt> 
<dd>shows current alarm.  </dd>
</dl> <h3>SECURITY</h3>
<dl> 
<dt><b>--identify</b></dt> 
<dd>get IMEI, manufacturer, model, product name and revision.</dd> 
<dt><b>--entersecuritycode {<i>PIN</i>|<i>PIN2</i>|<i>PUK</i>|<i>PUK2</i>|<i>SEC</i>}</b></dt> 
<dd>asks for the code and sends it to the phone. Code is read from terminal or from stdin.</dd> 
<dt><b>--getsecuritycode</b></dt> 
<dd>shows the currently set security code.</dd> 
<dt><b>--getsecuritycodestatus</b></dt> 
<dd>show if a security code is needed.</dd> 
<dt><b>--getlocksinfo</b></dt> 
<dd>show information about the (sim)locks of the phone: the lock data, whether a lock is open or closed, whether it is a user or factory lock and the number of unlock attempts.  </dd>
</dl> <h3>FILE</h3>
<p>Note that some phones (like Nokia 6610i) support only id based operations (gnokii options with &quot;byid&quot; suffix). Use gnokiifs for the transparent support.</p>
<dl> 
<dt><b>--getfilelist <i>remote_path</i></b></dt> 
<dd>lists files from the given directory. Use A:\* or B:\* to get the root directory from either phone memory or card memory.</dd> 
<dt><b>--getfiledetailsbyid [<i>id</i>]</b></dt> 
<dd>lists file details or directory contents from the entry identified by <i>id</i>. If no identifier is given, list the root directory contents.</dd> 
<dt><b>--getfileid <i>remote_filename</i></b></dt> 
<dd>gets id of the file.</dd> 
<dt><b>--getfile <i>remote_filename</i> [<i>local_filename</i>]</b></dt> 
<dd>gets file identified by name and path from the phone and stores it at the local computer.</dd> 
<dt><b>--getfilebyid <i>id</i> [<i>local_filename</i>]</b></dt> 
<dd>gets file identified by id from the phone and stores it at the local computer.</dd> 
<dt><b>--getallfiles <i>remote_path</i></b></dt> 
<dd>gets all files from the remote path.</dd> 
<dt><b>--putfile <i>local_filename</i> <i>remote_filename</i></b></dt> 
<dd>stores the file in the phone memory or on the memory card.</dd> 
<dt><b>--deletefile <i>remote_filename</i></b></dt> 
<dd>removes the file from the phone.</dd> 
<dt><b>--deletefilebyid <i>id</i></b></dt> 
<dd>removes the file from the phone.  </dd>
</dl> <h3>MISC</h3>
<dl> 
<dt><b>--keysequence</b></dt> 
<dd>emulates pressing keys on phone keyboard. Input is read from stdin.</dd>
<dd>Supported keys (any other char is ignored):</dd><dd><b>M</b> menu</dd> 
 
<dd><b>N</b> names</dd> 
 
<dd><b>P</b> power</dd> 
 
<dd><b>G</b> green phone</dd> 
 
<dd><b>R</b> red phone</dd> 
 
<dd><b>U</b> up</dd> 
 
<dd><b>D</b> down</dd> 
 
<dd><b>+</b> increase volume</dd> 
 
<dd><b>-</b> decrease volume</dd> 
 
<dd><b>0123456789#*</b> as is</dd>
<dd>Example: to increase volume</dd> 
 
<dd>echo &quot;+&quot; | gnokii --keysequence</dd> 
 
<dd>Note: this command isn't supported by all phones/drivers.  </dd></dl>
<dl> 
<dt><b>--enterchar</b></dt> 
<dd>emulates typing a character on phone keyboard. By emulating multiple pressions of keys, it can input all characters supported by the phone in use, but to input an SMS predictive text should be disabled. Input is read from stdin, with newline interpreted as the &quot;Menu&quot; key and escape interpreted as the &quot;Names&quot; key.</dd>
<dd>Note: this command isn't supported by all phones/drivers.  </dd></dl>
<dl> 
<dt><b>--listnetworks</b></dt> 
<dd>prints a list of cellular network operators with their 3-digits MCC (Mobile country code) and 2-digits MNC (Mobile Network Code).</dd>
<dd>Note: this command doesn't need a valid config or a phone to work.  </dd></dl>
<dl> 
<dt><b>--getnetworkinfo</b></dt> 
<dd>prints information about the network currently in use.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Various error messages are printed to standard error. The exit code is 0 for correct functioning. Errors which appear to be caused by invalid or abused command line parameters cause an exit code of 2, and other errors cause an exit code of 1.</p>
 <h2>BUGS</h2>
<p>We write quality software here ;) but see KNOWN_BUGS just in case. If you'd like to send us the bugreport please read the README and Bugs files.</p>
 <h2>AUTHOR</h2>
<p>Hugh Blemings &lt;hugh at blemings dot org&gt;, Pavel Janik ml. &lt;Pavel.Janik at suse dot cz&gt; and Pawel Kot &lt;gnokii at gmail dot com&gt;.</p>
<p>Manual page written by Dag Wieers &lt;dag at mind dot be&gt;, Pawel Kot &lt;gnokii at gmail dot com&gt; and Daniele Forsi &lt;daniele at forsi dot it&gt;.</p>
<p>See also Docs/CREDITS from gnokii sources.</p>
 <h2>COPYING</h2>
<p>This program is distributed under the GNU Public License Version 2, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p>gnokiid, xgnokii, mgnokiidev, ppm2nokia, sendsms, todologo</p>
