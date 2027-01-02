---
title: "backup_adddump(8)"
name: "backup_adddump"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_adddump/"
description: "backup_adddump – Defines a dump level in the dump hierarchy"
---

<p>backup_adddump – Defines a dump level in the dump hierarchy</p> <h2>SYNOPSIS</h2>
<p>backup adddump -dump &lt;dump level name&gt;+ [-expires &lt;expiration date&gt;+] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup addd -d &lt;dump level name&gt;+ [-e &lt;expiration date&gt;+] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup adddump</b> command creates one or more dump levels in the dump hierarchy stored in the Backup Database, and optionally assigns an expiration date to each one. All of the dump levels in the Backup Database collectively constitute the dump hierarchy.</p>
<p>Use the <b>-expires</b> argument to associate an expiration date with each dump level. When the Backup System subsequently creates a dump at the dump level, it uses the specified value to derive the dump's expiration date, which it records on the label of the tape (or backup data file). The Backup System refuses to overwrite a tape until after the latest expiration date of any dump that the tape contains, unless the <b>backup</b> <b>labeltape</b> command is used to relabel the tape. If a dump level does not have an expiration date, the Backup System treats dumps created at the level as expired as soon as it creates them.</p>
<p>(Note that the Backup System does not automatically remove a dump's record from the Backup Database when the dump reaches its expiration date, but only if the tape that contains the dump is recycled or relabeled. To remove expired and other obsolete dump records, use the <b>backup</b> <b>deletedump</b> command.)</p>
<p>Define either an absolute or relative expiration date:</p>
<ul> <li>An absolute expiration date defines the month/day/year (and, optionally, hour and minutes) at which a dump expires. If the expiration date predates the dump creation time, the Backup System immediately treats the dump as expired.</li> <li>A relative date defines the number of years, months, or days (or a combination of the three) after the dump's creation that it expires. When the Backup System creates a dump at the dump level, it calculates an actual expiration date by adding the relative date to the start time of the dump operation.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dump</b> &lt;<i>dump level name</i>&gt;+</dt> 
<dd>Names each dump level to add to the dump hierarchy. Precede full dump level names with a slash (for example, &quot;/full&quot;). Indicate an incremental dump level by preceding it with an ordered list of the dump levels directly above it in the hierarchy (its parent dump levels); use the slash as a separator. The parent dump levels must already exist. For example, the dump levels &quot;/full&quot; and &quot;/full/incremental1&quot; must exist when the incremental dump level &quot;/full/incremental1/incremental2&quot; is created. <p>Dump level names can have any number of levels, but cannot exceed 256 characters in length, including the slashes. The maximum length for any single level (the text between slashes) is 28 characters, not including the preceding slash.</p> <p>All alphanumeric characters are allowed in dump level names. Do not use the period (&quot;.&quot;), however, because it is the separator between the volume set name and dump level name in the dump name assigned automatically by the <b>backup dump</b> command. It is best not to include other metacharacters either; if using them, enclose them in double quotes (&quot; &quot;) when issuing the <b>backup adddump</b> command outside interactive mode.</p> </dd> 
<dt><b>-expires</b> &lt;<i>expiration date</i>&gt;+</dt> 
<dd>Defines the absolute or relative expiration date to associate with each dump level named by the <b>-dump</b> argument. Absolute expiration dates have the following format:  <pre>   [at] {NEVER | &lt;mm&gt;/&lt;dd&gt;/&lt;yyyy&gt; [&lt;hh&gt;:&lt;MM&gt;] }
    </pre> <p>where the optional word at is followed either by the string &quot;NEVER&quot;, which indicates that dumps created at the dump level never expire, or by a date value with a required portion (&lt;mm&gt; for month, &lt;dd&gt; for day, and &lt;yyyy&gt; for year) and an optional portion (&lt;hh&gt; for hours and &lt;MM&gt; for minutes).</p> <p>Omit the <i>hh:MM</i> portion to use the default of midnight (00:00 hours), or provide a value in 24-hour format (for example, &quot;20:30&quot; is 8:30 p.m.). Valid values for the year range from 1970 to 2037; higher values are not valid because the latest possible date in the standard UNIX representation is in February 2038. The command interpreter automatically reduces later dates to the maximum value.</p> <p>Relative expiration dates have the following format:</p>  <pre>   [in] [&lt;years&gt;y] [&lt;months&gt;m] [&lt;days&gt;d]
    </pre> <p>where the optional word in is followed by at least one of a number of years (maximum 9999) followed by the letter &quot;y&quot;, a number of months (maximum 12) followed by the letter &quot;m&quot;, or a number of days (maximum 31) followed by the letter &quot;d&quot;. If providing more than one of the three, list them in the indicated order. If the date that results from adding the relative expiration value to a dump's creation time is later than the latest possible date in the UNIX time representation, the Backup System automatically reduces it to that date.</p> </dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command defines a full dump called &quot;/1999&quot; with a relative expiration date of one year:</p>

<pre>   % backup adddump -dump /1999 -expires in 1y
</pre>
<p>The following command defines an incremental dump called &quot;/sunday1/monday&quot;1 with a relative expiration date of 13 days:</p>

<pre>   % backup adddump -dump /sunday1/monday1 -expires in 13d
</pre>
<p>The following command defines two dump incremental dump levels, &quot;/Monthly/Week1&quot; and &quot;/Monthly/Week2&quot;. Their parent, the full dump level &quot;/Monthly&quot;, must already exist. The expiration date for both levels is 12:00 a.m. on 1 January 2000.</p>

<pre>   % backup adddump -dump /Monthly/Week1 /Monthly/Week2 -expires at 01/01/2000
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_deldump</b>(8), <b>backup_deletedump</b>(8), <b>backup_listdumps</b>(8), <b>backup_setexp</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
