---
title: "gnustep(7)"
name: "gnustep"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gnustep/"
description: "GNUstep – A free implementation of the OpenStep standard"
---

<p>GNUstep – A free implementation of the OpenStep standard</p>
 <h2>DESCRIPTION</h2>
<p><b>GNUstep</b> provides an Object-Oriented application development framework and toolset for use on a wide variety of computer platforms. <b>GNUstep</b> is based on the original OpenStep specification provided by NeXT, Inc. (now Apple and called Cocoa).</p>
<p><b>GNUstep</b> is written in Objective-C, an object-oriented superset of the C programming language, similar to SmallTalk. However there exist a number of bridges and interfaces to develop <b>GNUstep</b> programs using other languages like JAVA or Ruby.</p>
<p>The <b>GNUstep</b> core system consists of the following parts, which are jointly referred to as <i>gnustep-core</i> :</p>
<dl> 
<dt><i>gnustep-make</i></dt> 
<dd>A set of scripts and makefiles that heavily ease the creation and maintenance of software projects.</dd> 
<dt><i>gnustep-base</i></dt> 
<dd>The FoundationKit libraries for non-GUI tools providing everything from string and array classes, filemanager classes to distributed objects.</dd> 
<dt><i>gnustep-gui</i></dt> 
<dd>The ApplicationKit containing widgets, workspace classes and means for applications to interact with the user. This is the frontend of <b>GNUstep</b>'s GUI part.</dd> 
<dt><i>gnustep-back</i></dt> 
<dd>This is the backend of <b>GNUstep</b>'s GUI part which does the actual rendering and event handling. It acts as a layer between gnustep-gui and the operating/drawing system. Backends exist for X11 (one using cairo, one using libart, one using xlib drawing) and win32.</dd>
</dl>
<p>Apart from the above, there exist a number of addon libraries related to GNUstep, like <b>Renaissance</b> which allows developers to specify an application's user interface in xml. For database access, there is <b>GDL2</b> - the GNUstep Database Library. Please refer to the <b>GNUstep</b> website for more information.</p>
<p><b>GNUstep</b> per default is self-contained. That means that all <b>GNUstep</b> applications, tools, libraries and add-ons are installed into the <b>GNUstep</b> directory hierarchy. However as of <i>gnustep-make-2.0.0</i> it is also possible to install everything in compliance with other filesystem hierarchies. See the <i>FilesystemLayouts</i> directory in the source package of <i>gnustep-make</i> for more information.</p>
<p>There are four domains which are searched for files: the System domain, which should only contain the core system files, the Local domain which stores all that has later been installed on the system, the Network domain which should be used for importing data from a remote system, and the User domain which resides in the user's home directory (mostly <i>~/GNUstep</i>).</p>
<p>A complete description of the default <b>GNUstep</b> layout can be found in the <i>filesystem.pdf</i>.</p>
 <h3>TOOLS AND APPLICATIONS</h3>
<p>In the world of GNUstep the term <i>tool</i> refers to command line programs whereas <i>applications</i> are fully fledged GUI programs. Naturally, <i>tools</i> reside in the domains' Tools folder, <i>applications</i> can be found in the domains' Applications folder.</p>
<p>Applications are either launched using the <b>openapp</b> command or from the Workspace.</p>
 <h3>SERVICES</h3>
<p>In <b>GNUstep</b> applications globally offer functionality to other applications through <i>services</i>. They can be reached through the Services menu entry in an application's main menu. Apart from <i>services</i> offered by applications, there may be programs whose sole purpose is the offering of services. They can be found in the domains' Libary/Services folders.</p>
<p>The <b>make_services</b> tool makes sure the services are known to other applications when a application is newly installed.</p>
 <h3>BUNDLES</h3>
<p>A bundle is a collection of resources making up a discrete package for use. There are currently three types of bundles: applications, frameworks and loadable bundles.</p>
<p>A loadable bundle is a kind of plug-in. There are two types of loadable bundles, namely plug-ins and palettes. The plug-in is normally referred to as a bundle, which can make it a bit confusing. A plug-in is a bundle that can be loaded by an application to provide additional functionality, while a palette is a plug-in for <b>GORM</b>, the interface builder. A palette is used to extend <b>GORM</b> with custom UI objects. Palettes have a <i>.palette</i> extension.</p>
 <h3>THE WORKSPACE</h3>
<p>The central place of the user interface is the <i>Workspace</i> or <i>Workspace Manager</i> which acts as an interface between the user and parts of the system like files, processes, etc. The GWorkspace application provides this functionality in GNUstep. See the GWorkspace website for more details.</p>
 <h3>DEVELOPER APPLICATIONS</h3>
<p>What would a development environment be without the applications to create applications? The applications provided by GNUstep for Rapid Application Development are:</p>
<dl> 
<dt>GORM</dt> 
<dd><b>GORM</b> is the interface modeler. With <b>GORM</b> you can quickly create the graphical interface of your application.</dd> 
<dt>Project Center</dt> 
<dd><b>Project Center</b> is the program where you can develop your program. It offers you automatic generation of <i>GNUmakefiles</i> , project maintenance and of course a code editor.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gcc/">gcc</a>(1), <a href="/docs/linux/man/1-gdnc/">gdnc</a>(1), <a href="/docs/linux/man/8-gdomap/">gdomap</a>(8), <a href="/docs/linux/man/1-gopen/">gopen</a>(1), gpbs(1), <a href="/docs/linux/man/1-make/">make</a>(1), <a href="/docs/linux/man/1-openapp/">openapp</a>(1)</p>
<p><b>GNUstep Websites:</b></p>
<dl> 
<dt>http://www.gnustep.org/</dt> 
<dd>Official GNUstep website</dd> 
<dt>http://wiki.gnustep.org/</dt> 
<dd>GNUstep Wiki (lots of useful information)</dd> 
<dt>http://savannah.gnu.org/projects/gnustep/</dt> 
<dd>GNUstep Project Page</dd> 
<dt>http://gnustep.made-it.com/</dt> 
<dd>GNUstep Documentation Library</dd> 
<dt>http://www.collaboration-world.com</dt> 
<dd>Collaboration World, the home of GNUmail</dd> 
<dt>http://www.gnustep.it/</dt> 
<dd>The home of GWorkspace, JIGS, Renaissance and programming tutorials.</dd>
</dl>
<p><b>Mailinglists</b></p>
<dl> 
<dt>http://www.gnustep.org/information/gethelp.html</dt> 
<dd>Mailing lists and mailing list archives.</dd>
</dl>
<p><b>IRC</b></p>
<dl> 
<dt>#GNUstep on FreeNode</dt> 
<dd>You are invited to join the #GNUstep IRC channel on FreeNode (irc.freenode.net).</dd>
</dl> <h2>HISTORY</h2>
<p><b>GNUstep</b> was at first a collaboration of two projects that wanted to create a single <b>GNUstep</b> project that complied to the OpenStep specification provided by NeXT Computer, Inc. and SunSoft, Inc. Development of this joint effort started around 1993-1994. For a more detailed history description see the GNUstep Documentation Library referenced in the <b>SEE ALSO</b> section.</p>
<p>GNUstep is developed and maintained by a large number of people. Please see &lt;http://www.gnustep.org/developers/whoiswho.html&gt; for a list.</p>
 <h2>AUTHORS</h2>
<p>This man-page was first written by Martin Brecher &lt;martin@mb-itconsulting.com&gt; in august of 2003.</p>
<p>In December 2007 it was expanded by Dennis Leeuw &lt;dleeuw@made-it.com&gt; and made to comply with the gnustep-make-2.0.x releases.</p>
