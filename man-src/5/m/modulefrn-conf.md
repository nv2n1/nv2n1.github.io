---
title: "ModuleFrn.conf(5)"
name: "modulefrn-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-modulefrn-conf/"
description: "ModuleFrn.conf – Configuration file for the SvxLink server Free Radio Network (FRN) module"
---

<p>ModuleFrn.conf – Configuration file for the SvxLink server Free Radio Network (FRN) module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the FRN module.</p>
<p>The FRN module is used to connect to Free Radio Network (FRN) servers.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink FRN module understands.</p> <h3>ModuleFrn</h3>
<dl> 
<dt><b>SERVER</b></dt> 
<dd>Free Radio Network (FRN) server hostname or ip address, you can find a list of active servers using FRN desktop application or at http://freeradionetwork.eu web page.</dd> 
<dt><b>PORT</b></dt> 
<dd>FRN server port number</dd> 
<dt><b>SERVER_BACKUP</b></dt> 
<dd>Free Radio Network (FRN) backup server hostname or ip address. When connectivity to main SERVER is not possible connection will fallback to this server.</dd> 
<dt><b>PORT_BACKUP</b></dt> 
<dd>FRN backup server port number</dd> 
<dt><b>VERSION</b></dt> 
<dd>Identify itself as a FRN client with this version.</dd> 
<dt><b>EMAIL_ADDRESS</b></dt> 
<dd>Your email address, which was used during registration.</dd> 
<dt><b>DYN_PASSWORD</b></dt> 
<dd>Password provided to you by FRN on registration.</dd> 
<dt><b>CLIENT_TYPE</b></dt> 
<dd>Type of the client: <br/> 0 - crosslink <br/> 1 - gateway <br/> 2 - pc only <p>Read more at http://freeradionetwork.eu/frnprotocol.htm web page.</p> </dd> 
<dt><b>CALLSIGN_AND_USER</b></dt> 
<dd>Your callsign and user name used during registration, for example &quot;1234, Bob&quot;.</dd> 
<dt><b>BAND_AND_CHANNEL</b></dt> 
<dd>In case of PC only user, this is 'PC Only'. In case of a crosslink this is 'Crosslink'. In case of a gateway this is the frequancy in full Mhz and kHz separated by a <br/> '.' (dot), followed by the mode 'FM', 'AM' or 'DIG', followed by a space and the squelch type 'CTC', 'DSC' or 'NONE' followed by the CTC frequency or ID code. <p>Examples: <br/> 446.03125FM CTC131.8 <br/> 28.12500AM <br/> 145.43750FM DCS828 <br/> 446.02625DIG CID123</p> </dd> 
<dt><b>DESCRIPTION</b></dt> 
<dd>Custom extra information about the node.</dd> 
<dt><b>COUNTRY</b></dt> 
<dd>Full name of the country.</dd> 
<dt><b>CITY_CITY_PART</b></dt> 
<dd>The city and the part of the city, or the part of the country and the city divided by a minus sign, for example &quot;City - Street&quot;.</dd> 
<dt><b>NET</b></dt> 
<dd>Network (room) where to connect, each server holds up to 32 networks (rooms).</dd> 
<dt><b>FRN_DEBUG</b></dt> 
<dd>Define to enable extensive module logging, including FRN request and response printout.</dd> 
<dt><b>DISABLE_RF</b></dt> 
<dd>Define to disable sending voice from FRN to RIG. Nothing will be transmitted by radio (could be switched ON by DTMF command later if needed)</dd>
</dl> <h2>FRN NEW USER REGISTRATION</h2>
<p>To register at FRN service it is possible to use native desktop client or just register using netcat:</p>
<p>echo 'IG:\ <br/> &lt;ON&gt;[CallsignAndUser]&lt;/ON&gt;\ <br/> &lt;EA&gt;[EMailAddress]&lt;/EA&gt;\ <br/> &lt;BC&gt;[BandAndChannel]&lt;/BC&gt;\ <br/> &lt;DS&gt;[Description]&lt;/DS&gt;\ <br/> &lt;NN&gt;[Country]&lt;/NN&gt;\ <br/> &lt;CT&gt;[CityCityPart]&lt;/CT&gt;' | nc -v sysman.freeradionetwork.eu 10025</p>
<p>FRN System Manager should return OK in case of successful registration.</p>
<p>More information about new user registration is available at http://freeradionetwork.eu/frnprotocol.htm</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleFrn.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleFrn.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>
