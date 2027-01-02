---
title: "xymon-xmh(5)"
name: "xymon-xmh"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xymon-xmh/"
description: "Xymon-XMH-variables – Configuration items available online"
---

<p>Xymon-XMH-variables – Configuration items available online</p>
 <h2>DESCRIPTION</h2>
<p>The <i>hosts.cfg(5)</i> file is the most important configuration file for all of the Xymon programs. This file contains the full list of all the systems monitored by Xymon, including the set of tests and other configuration items stored for each host.</p>
<p>Although the file is in text format and can be searched using tools like <i>xymongrep(1)</i> it can be difficult to pick out specific fields from the configuration due to quoting and other text parsing issues. So Xymon allows for querying this information directly from the <i>xymond</i> daemon via the &quot;xymondboard&quot; command. So the information can be provided together with the current status of a host and/or test. This is done by adding a &quot;fields&quot; definition to the &quot;xymondboard&quot; command.</p>
 <h2>XMH items</h2>
<p>Except where specified below, all items return the text of a particular setting from the hosts.cfg file, or an empty string if the setting has not been set for the host that is queried.</p>

<dl> 
<dt>XMH_ALLPAGEPATHS</dt> 
<dd>List of all pages where the host is found, using the filename hierarchy page path.  </dd> 
<dt>XMH_BROWSER</dt> 
<dd>Value of the &quot;browser&quot; tag.  </dd> 
<dt>XMH_CLASS</dt> 
<dd>The host &quot;class&quot; (if reported by a Xymon client), or the value of the CLASS tag.  </dd> 
<dt>XMH_CLIENTALIAS</dt> 
<dd>Value of the CLIENT tag.  </dd> 
<dt>XMH_COMMENT</dt> 
<dd>Value of the COMMENT tag.  </dd> 
<dt>XMH_COMPACT</dt> 
<dd>Value of the COMPACT tag.  </dd> 
<dt>XMH_DEPENDS</dt> 
<dd>Value of the DEPENDS tag.  </dd> 
<dt>XMH_DESCRIPTION</dt> 
<dd>Value of the DESCR tag.  </dd> 
<dt>XMH_DGNAME</dt> 
<dd>The text string from the hosts.cfg &quot;group&quot; definition (group, group-only, group-except) in which the host is defined.  </dd> 
<dt>XMH_DISPLAYNAME</dt> 
<dd>Value of the NAME tag.  </dd> 
<dt>XMH_DOCURL</dt> 
<dd>Value of the DOC tag.  </dd> 
<dt>XMH_DOWNTIME</dt> 
<dd>Value of the DOWNTIME tag.  </dd> 
<dt>XMH_PULLDATA</dt> 
<dd>Value of the PULLDATA tag (including IP:PORT, if any)  </dd> 
<dt>XMH_FLAG_DIALUP</dt> 
<dd>Value of the &quot;dialup&quot; tag.  </dd> 
<dt>XMH_FLAG_HIDEHTTP</dt> 
<dd>Value of the HIDEHTTP tag.  </dd> 
<dt>XMH_FLAG_LDAPFAILYELLOW</dt> 
<dd>Value of the &quot;ldapyellowfail&quot; tag.  </dd> 
<dt>XMH_FLAG_MULTIHOMED</dt> 
<dd>Value of the MULTIHOMED tag.  </dd> 
<dt>XMH_FLAG_NOBB2</dt> 
<dd>Value of the &quot;nobb2&quot; tag (deprecated, use NONONGREEN instead).  </dd> 
<dt>XMH_FLAG_NOCLEAR</dt> 
<dd>Value of the NOCLEAR tag.  </dd> 
<dt>XMH_FLAG_NOCLIENT</dt> 
<dd>Value of the &quot;noclient&quot; tag.  </dd> 
<dt>XMH_FLAG_NOCONN</dt> 
<dd>Value of the &quot;noconn&quot; tag.  </dd> 
<dt>XMH_FLAG_NODISP</dt> 
<dd>Value of the &quot;nodisp&quot; tag.  </dd> 
<dt>XMH_FLAG_NOINFO</dt> 
<dd>Value of the &quot;noinfo&quot; atg.  </dd> 
<dt>XMH_FLAG_NONONGREEN</dt> 
<dd>Value of the &quot;nonongreen&quot; tag.  </dd> 
<dt>XMH_FLAG_NOPING</dt> 
<dd>Value of the &quot;noping&quot; tag.  </dd> 
<dt>XMH_FLAG_NOSSLCERT</dt> 
<dd>Value of the &quot;nosslcert&quot; tag.  </dd> 
<dt>XMH_FLAG_NOTRACE</dt> 
<dd>Value of the &quot;notrace&quot; tag.  </dd> 
<dt>XMH_FLAG_NOTRENDS</dt> 
<dd>Value of the &quot;notrends&quot; tag.  </dd> 
<dt>XMH_FLAG_PREFER</dt> 
<dd>Value of the &quot;prefer&quot; tag.  </dd> 
<dt>XMH_FLAG_TESTIP</dt> 
<dd>Value of the &quot;testip&quot; tag.  </dd> 
<dt>XMH_FLAG_TRACE</dt> 
<dd>Value of the &quot;trace&quot; tag.  </dd> 
<dt>XMH_GROUPID</dt> 
<dd>Number of the group where the host is listed - first group is 0. If a host is present on multiple pages, this is the number of the group for the first page where the host is found.  </dd> 
<dt>XMH_HOLIDAYS</dt> 
<dd>Value of the &quot;holidays&quot; tag.  </dd> 
<dt>XMH_HOSTNAME</dt> 
<dd>The name of the host.  </dd> 
<dt>XMH_HTTPHEADERS</dt> 
<dd>Value of the &quot;httphdr&quot; tag.  </dd> 
<dt>XMH_IP</dt> 
<dd>The IP-address of the host (as specified in hosts.cfg).  </dd> 
<dt>XMH_LDAPLOGIN</dt> 
<dd>Value of the &quot;ldaplogin&quot; tag.  </dd> 
<dt>XMH_NET</dt> 
<dd>Value of the NET tag.  </dd> 
<dt>XMH_NK</dt> 
<dd>Value of the NK tag (deprecated).  </dd> 
<dt>XMH_NKTIME</dt> 
<dd>Value of the NKTIME tag (deprecated).  </dd> 
<dt>XMH_NOCOLUMNS</dt> 
<dd>Value of the NOCOLUMNS tag.  </dd> 
<dt>XMH_NOPROP</dt> 
<dd>Value of the NOPROP tag.  </dd> 
<dt>XMH_NOPROPACK</dt> 
<dd>Value of the NOPROPACK tag.  </dd> 
<dt>XMH_NOPROPPURPLE</dt> 
<dd>Value of the NOPROPPURPLE tag.  </dd> 
<dt>XMH_NOPROPRED</dt> 
<dd>Value of the NOPROPRED tag.  </dd> 
<dt>XMH_NOPROPYELLOW</dt> 
<dd>Value of the NOPROPYELLOW tag.  </dd> 
<dt>XMH_NOTAFTER</dt> 
<dd>Value of the NOTAFTER tag.  </dd> 
<dt>XMH_NOTBEFORE</dt> 
<dd>Value of the NOTBEFORE tag.  </dd> 
<dt>XMH_OS</dt> 
<dd>The host operating system (if reported by a Xymon client), or the value of the OS tag.  </dd> 
<dt>XMH_PAGEINDEX</dt> 
<dd>Index of the host on the page where it is shown, first host has index 0.  </dd> 
<dt>XMH_PAGENAME</dt> 
<dd>Name of the page where the host is shown (see also XMH_PAGEPATH).  </dd> 
<dt>XMH_PAGEPATH</dt> 
<dd>File path to the page where the host is shown.  </dd> 
<dt>XMH_PAGEPATHTITLE</dt> 
<dd>Title of the full path to the page where the host is shown.  </dd> 
<dt>XMH_PAGETITLE</dt> 
<dd>Title of the page where the host is shown.  </dd> 
<dt>XMH_RAW</dt> 
<dd>All configuration settings for the host. Settings are separated by a pipe-sign.  </dd> 
<dt>XMH_REPORTTIME</dt> 
<dd>Value of the REPORTTIME tag.  </dd> 
<dt>XMH_SSLDAYS</dt> 
<dd>Value of the &quot;ssldays&quot; tag.  </dd> 
<dt>XMH_SSLMINBITS</dt> 
<dd>Value of the &quot;sslbits&quot; tag.  </dd> 
<dt>XMH_TRENDS</dt> 
<dd>Value of the TRENDS tag.  </dd> 
<dt>XMH_WARNPCT</dt> 
<dd>Value of the WARNPCT tag.  </dd> 
<dt>XMH_WARNSTOPS</dt> 
<dd>Value of the WARNSTOPS tag.  </dd> 
<dt>XMH_WML</dt> 
<dd>Value of the WML tag.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>xymon(1), hosts.cfg(5), xymongrep(1)</p>
