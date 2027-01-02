---
title: "auinfo(1)"
name: "auinfo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auinfo/"
description: "auinfo – show information about a Network Audio System server"
---

<p>auinfo – show information about a Network Audio System server</p> <h2>SYNOPSIS</h2>
<pre><code>auinfo [-audio servername]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>auinfo</i> program provides information describing a Network Audio System server. It lists the capabilities of the server, the devices that are attached to it, the data formats that are accepted, and any predefined sounds that have been stored in the server.</p> <h2>EXAMPLE</h2>
<p>The following example shows the output produced by <i>auinfo</i> when connected to an NCD MCX(tm) display station:</p>
<pre>Audio Server:           tcp/lemkemcx:8000
Version Number:         2.0
Vendor:                 Network Computing Devices Inc.
Vendor Release:         3000
Min Sample Rate:        1000
Max Sample Rate:        52000
Max Tracks:             32
Number of Formats:      7
Formats:                ULAW8  LinearUnsigned8  LinearSigned8  
                        LinearSigned16MSB  LinearUnsigned16MSB  
                        LinearSigned16LSB  LinearUnsigned16LSB  
Number of Elem Types:   11
Element Types:          ImportClient  ImportDevice  ImportBucket  Bundle  
                        MultiplyConstant  AddConstant  Sum  ExportClient  
                        ExportDevice  ExportBucket  ExportMonitor  
Number of Wave Forms:   0
Number of Actions:      2
Actions:                ChangeState  SendNotify  
Number of Devices:      5
    Device 0:
        Changable:      Gain  LineMode  
        ID:             0x34
        Kind:           PhysicalInput
        Use:            Import  
        Format:         LinearSigned16MSB
        Num Tracks:     1
        Access:         Import  List  
        Description:    &quot;Mono Channel Input&quot;
        Min Rate:       1000
        Max Rate:       52000
        Location:       Left  Right  External  
        Gain Percent:   15
        Line Mode:      High
    Device 1:
        Changable:      Gain  
        ID:             0x32
        Kind:           PhysicalOutput
        Use:            Export  
        Format:         LinearSigned16MSB
        Num Tracks:     2
        Access:         Export  List  
        Description:    &quot;Stereo Channel Output&quot;
        Min Rate:       1000
        Max Rate:       52000
        Location:       Left  Right  External  
        Gain Percent:   24
        Num Children:   2
        Children:       0x30 0x31 
    Device 2:
        Changable:      Gain  
        ID:             0x33
        Kind:           PhysicalOutput
        Use:            Export  
        Format:         LinearSigned16MSB
        Num Tracks:     1
        Access:         Export  List  
        Description:    &quot;Mono Channel Output&quot;
        Min Rate:       1000
        Max Rate:       52000
        Location:       Left  Right  External  
        Gain Percent:   24
        Num Children:   2
        Children:       0x30 0x31 
    Device 3:
        Changable:      Gain  
        ID:             0x31
        Kind:           PhysicalOutput
        Use:            Export  
        Format:         LinearSigned16MSB
        Num Tracks:     1
        Access:         Export  List  
        Description:    &quot;Right Channel Output&quot;
        Min Rate:       1000
        Max Rate:       52000
        Location:       Right  External  
        Gain Percent:   24
        Num Children:   0
    Device 4:
        Changable:      Gain  
        ID:             0x30
        Kind:           PhysicalOutput
        Use:            Export  
        Format:         LinearSigned16MSB
        Num Tracks:     1
        Access:         Export  List  
        Description:    &quot;Left Channel Output&quot;
        Min Rate:       1000
        Max Rate:       52000
        Location:       Left  External  
        Gain Percent:   24
        Num Children:   0
Number of Buckets:      0
    Bucket 0:
        ID:             0x1400008
        Kind:           Bucket
        Use:            Import  Export  
        Format:         ULAW8
        Num Tracks:     1
        Access:         Import  Export  Destroy  List  
        Description:    &quot;Monty Python - Australian Table Wines&quot;
        Sample Rate:    8000
        Num Samples:    697944
    Bucket 1:
        ID:             0x1400007
        Kind:           Bucket
        Use:            Import  Export  
        Format:         LinearUnsigned8
        Num Tracks:     1
        Access:         Import  Export  Destroy  List  
        Description:    &quot;&quot;I'm sorry Dave, I can't do that&quot; - HAL from 2001&quot;
        Sample Rate:    22255
        Num Samples:    85504
    Bucket 2:
        ID:             0x1400006
        Kind:           Bucket
        Use:            Import  Export  
        Format:         LinearUnsigned8
        Num Tracks:     1
        Access:         Import  Export  Destroy  List  
        Description:    &quot;&quot;He's dead, Jim&quot; - Dr. McCoy&quot;
        Sample Rate:    11128
        Num Samples:    31602
</pre>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-audio</i> is not specified on the command line.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>If <b>AUDIOSERVER</b> is not set, this variable is examined to find the name of the corresponding X Window System display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc. <br/> See <i>nas(1)</i> for a full statement of rights and permissions.</p> <h2>AUTHOR</h2>
<p>Jim Fulton, Network Computing Devices, Inc.</p>
