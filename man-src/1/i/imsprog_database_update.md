---
title: "IMSProg_database_update(1)"
name: "imsprog_database_update"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imsprog_database_update/"
description: "IMSProg_database_update – IMSProg programmer chip database update script."
---

<p>IMSProg_database_update – IMSProg programmer chip database update script.</p> <h2>SYNOPSIS</h2>
<pre><code>IMSProg_database_update</code></pre><h2>DESCRIPTION</h2>
<p>IMSProg - QT-based GUI application - I2C, MicroWire and SPI EEPROM/Flash chip programmer for CH341a/CH347t devices. The IMSProm is a free I2C EEPROM programmer tool for CH341A device based on QhexEdit2 and modify SNANDer programmer.</p>
<p>IMSProg consists of three executable modules:</p>
<p>1. IMSProg - the chip programmer itself.</p>
<p>2. IMSProg_editor - chip database editor.</p>
<p>3. <b>IMSProg_database_update</b> - online chip database update from the external web-server.</p>
<p>IMSProg_database_update uses the zenity graphical Gnome utility. Once started, it copies the downloaded database to the ~/.local/imsprog folder. The script then displays the number of of chips in the database before and after the upgrade.</p>
<p>Homepage: https://antenna-dvb-t2.ru/IMSProg.php</p>
<p>GitHub: https://github.com/bigbigmdm/IMSProg</p>
<p>Launchpad: https://launchpad.net/~bigmdm/+archive/ubuntu/imsprog</p> <h2>OPTIONS</h2>
<p>Since the program has a graphical interface, you must open the HTML manual with a web browser to use it. This can be done, for example, by using the command:</p>
<p><b>firefox /usr/share/doc/imsprog/html/index.html</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Mikhail Medvedev. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3.</p>
<p>The complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-3.</p>
