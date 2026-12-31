---

title: "hp-scan(1)"
name: "hp-scan"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-scan/"
description: "SANE-based scan utility for HPLIP supported all-in-one/mfp devices."
---

<p>SANE-based scan utility for HPLIP supported all-in-one/mfp devices.</p> <h2>SYNOPSIS</h2>
<pre><code>hp-scan [DEVICE_URI|PRINTER_NAME] [MODE] [OPTIONS]</code></pre><h2>PRINTER|DEVICE-URI</h2>
<dl> 
<dt>To specify a device-URI:</dt> 
<dd>-d&lt;device-uri&gt; or --device=&lt;device-uri&gt;</dd> 
<dt>To specify a CUPS printer:</dt> 
<dd>-p&lt;printer&gt; or --printer=&lt;printer&gt;</dd>
</dl> <h2>MODE</h2>
<dl> 
<dt>Run in interactive mode:</dt> 
<dd>-i or --interactive</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>Run in debug mode:</dt> 
<dd>-g (same as option: -ldebug)</dd> 
<dt>This help information:</dt> 
<dd>-h or --help</dd>
</dl> <h2>OPTIONS (GENERAL)</h2>
<dl> 
<dt>Scan destinations:</dt> 
<dd>-s&lt;dest_list&gt; or --dest=&lt;dest_list&gt; where &lt;dest_list&gt; is a comma separated list containing one or more of: 'file' , 'viewer', 'editor', 'pdf', or 'print'. Use only commas between values, no spaces.</dd> 
<dt>Scan mode:</dt> 
<dd>-m&lt;mode&gt; or --mode=&lt;mode&gt;. Where &lt;mode&gt; is 'gray'*, 'color' or 'lineart'.</dd> 
<dt>Scanning resolution:</dt> 
<dd>-r&lt;resolution_in_dpi&gt; or --res=&lt;resolution_in_dpi&gt; or --resolution=&lt;resolution_in_dpi&gt; where 300 is default.</dd> 
<dt>Image resize:</dt> 
<dd>--resize=&lt;scale_in_%&gt; (min=1%, max=400%, default=100%)</dd> 
<dt>Color Dropout Red :</dt> 
<dd>-color_dropout_red_value=&lt;color_dropout_red_value&gt; or --color_dropout_red_value=&lt;color_dropout_red_value&gt;</dd> 
<dt>Color Dropout Green :</dt> 
<dd>-color_dropout_green_value=&lt;color_dropout_green_value&gt; or --color_dropout_green_value=&lt;color_dropout_green_value&gt;</dd> 
<dt>Color Dropout Blue :</dt> 
<dd>-color_dropout_blue_value=&lt;color_dropout_blue_value&gt; or --color_dropout_blue_value=&lt;color_dropout_blue_value&gt;</dd> 
<dt>Color Dropout Range :</dt> 
<dd>-color_range=&lt;color_range&gt; or --color_range=&lt;color_range&gt;</dd> 
<dt>Image contrast:</dt> 
<dd>-c=&lt;contrast&gt; or --contrast=&lt;contrast&gt; The contrast range varies from device to device.</dd> 
<dt>Image brightness:</dt> 
<dd>-b=&lt;brightness&gt; or --brightness=&lt;brightness&gt; The brightness range varies from device to device.</dd> 
<dt>ADF mode:</dt> 
<dd>--adf (Note, only PDF output is supported when using the ADF) --duplex or --dup for duplex scanning using ADF.</dd>
</dl> <h2>OPTIONS (SCAN AREA)</h2>
<dl> 
<dt>Specify the units for area/box measurements:</dt> 
<dd>-t&lt;units&gt; or --units=&lt;units&gt; where &lt;units&gt; is 'mm'*, 'cm', 'in', 'px', or 'pt' ('mm' is default).</dd> 
<dt>Scan area:</dt> 
<dd>-a&lt;tlx&gt;,&lt;tly&gt;,&lt;brx&gt;,&lt;bry&gt; or --area=&lt;tlx&gt;,&lt;tly&gt;,&lt;brx&gt;,&lt;bry&gt; Coordinates are relative to the upper left corner of the scan area. Units for tlx, tly, brx, and bry are specified by -t/--units (default is 'mm'). Use only commas between values, no spaces.</dd> 
<dt>Scan box:</dt> 
<dd>--box=&lt;tlx&gt;,&lt;tly&gt;,&lt;width&gt;,&lt;height&gt; tlx and tly coordinates are relative to the upper left corner of the scan area. Units for tlx, tly, width, and height are specified by -t/--units (default is 'mm'). Use only commas between values, no spaces.</dd> 
<dt>Top left x of the scan area:</dt> 
<dd>--tlx=&lt;tlx&gt; Coordinates are relative to the upper left corner of the scan area. Units are specified by -t/--units (default is 'mm').</dd> 
<dt>Top left y of the scan area:</dt> 
<dd>--tly=&lt;tly&gt; Coordinates are relative to the upper left corner of the scan area. Units are specified by -t/--units (default is 'mm').</dd> 
<dt>Bottom right x of the scan area:</dt> 
<dd>--brx=&lt;brx&gt; Coordinates are relative to the upper left corner of the scan area. Units are specified by -t/--units (default is 'mm').</dd> 
<dt>Bottom right y of the scan area:</dt> 
<dd>--bry=&lt;bry&gt; Coordinates are relative to the upper left corner of the scan area. Units are specified by -t/--units (default is 'mm').</dd> 
<dt>Specify the scan area based on a paper size:</dt> 
<dd>--size=&lt;paper size name&gt; where &lt;paper size name&gt; is one of: 3x5, 4x6, 5x7, a2_env, a3, a4, a5, a6, b4, b5, c6_env, dl_env, exec, flsa, higaki, japan_env_3, japan_env_4, legal, letter, no_10_env, oufufu-hagaki, photo, super_b</dd> 
<dt>Crop out edges from the scan area:</dt> 
<dd>--edge_erase_value=&lt;border crop value in inch&gt; where &lt;border crop value in inch&gt; is in range of: [0-1]inch</dd>
</dl> <h2>OPTIONS ('FILE' DEST)</h2>
<dl> 
<dt>Filename for 'file' destination:</dt> 
<dd>-o&lt;file&gt; or -f&lt;file&gt; or --file=&lt;file&gt; or --output=&lt;file&gt;</dd>
</dl> <h2>OPTIONS ('PDF' DEST)</h2>
<dl> 
<dt>PDF viewer application:</dt> 
<dd>--pdf=&lt;pdf_viewer&gt;</dd>
</dl> <h2>OPTIONS ('VIEWER' DEST)</h2>
<dl> 
<dt>Image viewer application:</dt> 
<dd>-v&lt;viewer&gt; or --viewer=&lt;viewer&gt;</dd>
</dl> <h2>OPTIONS ('EDITOR' DEST)</h2>
<dl> 
<dt>Image editor application:</dt> 
<dd>-e&lt;editor&gt; or --editor=&lt;editor&gt;</dd>
</dl> <h2>OPTIONS ('EMAIL' DEST)</h2>
<dl> 
<dt>From: address for 'email' dest:</dt> 
<dd>--email-from=&lt;email_from_address&gt; (required for 'email' dest.)</dd> 
<dt>To: address for 'email' dest:</dt> 
<dd>--email-to=&lt;email__to_address&gt; (required for 'email' dest.)</dd> 
<dt>Email subject for 'email' dest:</dt> 
<dd>--email-subject=&quot;&lt;subject&gt;&quot; or --subject=&quot;&lt;subject&gt;&quot; Use double quotes (&quot;) around the subject if it contains space characters.</dd> 
<dt>Note or message for the 'email' dest:</dt> 
<dd>--email-msg=&quot;&lt;msg&gt;&quot; or --email-note=&quot;&lt;note&gt;&quot; Use double quotes (&quot;) around the note/message if it contains space characters.</dd>
</dl> <h2>OPTIONS ('PRINTER' DEST)</h2>
<dl> 
<dt>Printer queue/printer dest:</dt> 
<dd>--dp=&lt;printer_name&gt; or --dest-printer=&lt;printer_name&gt;</dd> 
<dt>Printer device-URI dest:</dt> 
<dd>--dd=&lt;device-uri&gt; or --dest-device=&lt;device-uri&gt;</dd>
</dl> <h2>OPTIONS (ADVANCED)</h2>
<dl> 
<dt>Set the scanner compression mode:</dt> 
<dd>-x&lt;mode&gt; or --compression=&lt;mode&gt;, &lt;mode&gt;='raw', 'none' or 'jpeg' ('jpeg' is default) ('raw' and 'none' are equivalent)</dd>
</dl>  <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
