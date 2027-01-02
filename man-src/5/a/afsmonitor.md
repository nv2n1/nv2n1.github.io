---
title: "afsmonitor(5)"
name: "afsmonitor"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afsmonitor/"
description: "afsmonitor – Provides instructions for the afsmonitor command"
---

<p>afsmonitor – Provides instructions for the afsmonitor command</p> <h2>DESCRIPTION</h2>
<p>The afsmonitor configuration file determines which machines the <b>afsmonitor</b> command probes for File Server or Cache Manager statistics and which statistics it gathers. Use the <b>-config</b> argument to the <b>afsmonitor</b> command to identify the configuration file to use.</p>
<p>The instructions that can appear in the configuration file are as follows:</p>
<dl> 
<dt>cm &lt;<i>host name</i>&gt;</dt> 
<dd>Names a client machine for which to display Cache Manager statistics. The order of &quot;cm&quot; lines in the file determines the order in which client machines appear from top to bottom on the &quot;System Overview&quot; and &quot;Cache Managers&quot; output screens.</dd> 
<dt>fs &lt;<i>host name</i>&gt;</dt> 
<dd>Names a file server machine for which to display File Server statistics. The order of &quot;fs&quot; lines in the file determines the order in which file server machines appear from top to bottom on the &quot;System Overview&quot; and &quot;File Servers&quot; output screens.</dd> 
<dt>thresh (fs | cm) &lt;<i>field</i>&gt; &lt;<i>thresh</i>&gt; [&lt;<i>cmd</i>&gt;] [&lt;<i>arg</i>&gt; ...]</dt> 
<dd>Assigns the threshold value <i>thresh</i> to the statistic <i>field</i>, for either a File Server statistic (&quot;fs&quot;) or a Cache Manager statistic (&quot;cm&quot;). The optional <i>cmd</i> field names a binary or script to execute each time the value of the statistic changes from being below <i>thresh</i> to being at or above <i>thresh</i>. A change between two values that both exceed <i>thresh</i> does not retrigger the binary or script. The optional <i>arg</i> fields are additional values that the <b>afsmonitor</b> program passes as arguments to the <i>cmd</i> command. If any of them include one or more spaces, enclose the entire field in double quotes. <p>The <b>afsmonitor</b> program passes the following parameters to the <i>cmd</i>:</p>  <pre>    &lt;hostname&gt; (fs|cm) &lt;field&gt; &lt;thresh&gt; &lt;actual&gt; [&lt;arg&gt; ...]
    </pre> <p>The parameters &quot;fs&quot;, &quot;cm&quot;, &lt;field&gt;, &lt;thresh&gt;, and &lt;arg&gt; correspond to the values with the same name on the thresh line. The &lt;hostname&gt; parameter identifies the file server or client machine where the statistic has crossed the threshold, and the &lt;actual&gt; parameter is the actual value of &lt;field&gt; that exceeds the threshold value.</p> <p>Use the &quot;thresh&quot; line to set either a global threshold, which applies to all file server machines listed on &quot;fs&quot; lines or client machines listed on &quot;cm&quot; lines in the configuration file, or a machine-specific threshold, which applies to only one file server or client machine.</p> </dd>
</dl> <ul> <li>To set a global threshold, place the thresh line before any of the &quot;fs&quot; or &quot;cm&quot; lines in the file.</li> <li>To set a machine-specific threshold, place the thresh line below the corresponding &quot;fs&quot; or &quot;cm&quot; line, and above any other &quot;fs&quot; or &quot;cm&quot; lines. A machine-specific threshold value always overrides the corresponding global threshold, if set. Do not place a &quot;thresh fs&quot; line directly after a &quot;cm&quot; line or a &quot;thresh cm&quot; line directly after a &quot;fs&quot; line.</li>
</ul> 
<dl> 
<dt>show (fs | cm) <i>field/group/section</i></dt> 
<dd>Specifies which individual statistic, group of statistics, or section of statistics to display on the &quot;File Servers&quot; screen (&quot;fs&quot;) or &quot;Cache Managers&quot; screen (&quot;cm&quot;) and the order in which to display them. The appendix of <b>afsmonitor</b> statistics in the <i>OpenAFS Administration</i> <i>Guide</i> specifies the group and section to which each statistic belongs. Include as many &quot;show&quot; lines as necessary to customize the screen display as desired, and place them anywhere in the file. The top-to-bottom order of the &quot;show&quot; lines in the configuration file determines the left-to-right order in which the statistics appear on the corresponding screen. <p>If there are no &quot;show&quot; lines in the configuration file, then the screens display all statistics for both Cache Managers and File Servers. Similarly, if there are no &quot;show fs&quot; lines, the &quot;File Servers&quot; screen displays all file server statistics, and if there are no &quot;show cm&quot; lines, the &quot;Cache Managers&quot; screen displays all client statistics.</p> </dd> 
<dt># <i>comments</i></dt> 
<dd>Precedes a line of text that the afsmonitor program ignores because of the initial number (&quot;#&quot;) sign, which must appear in the very first column of the line.</dd> 
<dt><b>version</b></dt> 
<dd>Print the OpenAFS command suite version and then exit.</dd>
</dl>
<p>For a list of the values that can appear in the <i>field/group/section</i> field of a &quot;show&quot; instruction, see the <b>afsmonitor</b> statistics appendix to the <i>OpenAFS Administration Guide</i>.</p> <h2>SEE ALSO</h2>
<p><b>afsmonitor</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
