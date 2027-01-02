---
title: "swupdate(1)"
name: "swupdate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swupdate/"
description: "swupdate – SWUpdate Documentation [image]"
---

<p>swupdate – SWUpdate Documentation [image]</p>
<p>SWUpdate provides a reliable way to update the software on an embedded system. Sources are hosted at &lt;https://github.com/sbabic/swupdate&gt;. Do not forget to <i>star</i> SWUpdate.</p> <h2>SOFTWARE MANAGEMENT ON EMBEDDED SYSTEMS</h2>
<p>As Embedded Systems become more and more complex, their software reflects the augmented complexity. It is vital that the software on an embedded system can be updated in an absolutely reliable way, as new features and fixes are added.</p>
<p>On a Linux-based system, we can find in most cases the following elements:</p> <ul> <li>the boot loader.</li> <li>the kernel and the DT (Device Tree) file.</li> <li>the root file system</li> <li>other file systems, mounted at a later point</li> <li>customer data, in raw format or on a file system</li> <li>application specific software. For example, firmware to be downloaded on connected micro-controllers, and so on.</li>
</ul><p>Generally speaking, in most cases it is required to update kernel and root file system, preserving user data - but cases vary.</p>
<p>In only a few cases it is required to update the boot loader, too. In fact, updating the boot loader is quite always risky, because a failure in the update breaks the board. Restoring a broken board is possible in some cases, but this is not left in most cases to the end user and the system must be sent back to the manufacturer.</p>
<p>There are a lot of different concepts about updating the software. I like to expose some of them, and then explain why I have implemented this project.</p> <h3>Updating through the boot loader</h3>
<p>Boot loaders do much more as simply start the kernel. They have their own shell and can be managed using a processor's peripheral, in most cases a serial line. They are often script-able, letting possible to implement some kind of software update mechanism.</p>
<p>However, I found some drawbacks in this approach, that let me search for another solution, based on an application running on Linux:</p> <h3>Boot loaders have limited access to peripherals</h3>
<p>Not all peripherals supported by the kernel are available with the boot loader. When it makes sense to add support to the kernel, because the peripheral is then available by the main application, it does not always make sense to duplicate the effort to port the driver to the boot loader.</p> <h3>Boot loader's drivers are not updated</h3>
<p>Boot loader's drivers are mostly ported from the Linux kernel, but due to adaptations they are not later fixed or synchronized with the kernel, while bug fixes flow regularly in the Linux kernel. Some peripherals can then work in a not reliable ways, and fixing the issues can be not easy. Drivers in boot loaders are more or less a fork of the respective drivers in kernel.</p>
<p>As example, the UBI / UBIFS for NAND devices contains a lot of fixes in the kernel, that are not ported back to the boot loaders. The same can be found for the USB stack. The effort to support new peripherals or protocols is better to be used for the kernel as for the boot loaders.</p> <h3>Reduced file systems</h3>
<p>The number of supported file systems is limited and porting a file system to the boot loader requires high effort.</p> <h3>Network support is limited</h3>
<p>Network stack is limited, generally an update is possible via UDP but not via TCP.</p> <h3>Interaction with the operator</h3>
<p>It is difficult to expose an interface to the operator, such as a GUI with a browser or on a display.</p>
<p>A complex logic can be easier implemented inside an application else in the boot loader. Extending the boot loader becomes complicated because the whole range of services and libraries are not available.</p> <h3>Boot loader's update advantages</h3>
<p>However, this approach has some advantages, too:</p> <dl> 
<dt>•</dt> 
<dd>software for update is generally simpler. - smaller footprint: a stand-alone application only for software management requires an own kernel and a root file system. Even if their size can be trimmed dropping what is not required for updating the software, their size is not negligible.</dd>
</dl><h3>Updating through a package manager</h3>
<p>All Linux distributions are updating with a package manager. Why is it not suitable for embedded ?</p>
<p>I cannot say it cannot be used, but there is an important drawback using this approach. Embedded systems are well tested with a specific software. Using a package manager can put weirdness because the software itself is not anymore <i>atomic</i>, but split into a long list of packages. How can we be assured that an application with library version x.y works, and also with different versions of the same library? How can it be successfully tested?</p>
<p>For a manufacturer, it is generally better to say that a new release of software (well tested by its test engineers) is released, and the new software (or firmware) is available for updating. Splitting in packages can generate nightmare and high effort for the testers.</p>
<p>The ease of replacing single files can speed up the development, but it is a software-versions nightmare at the customer site. If a customer report a bug, how can it is possible that software is &quot;version 2.5&quot; when a patch for some files were sent previously to the customer ?</p>
<p>An atomic update is generally a must feature for an embedded system.</p> <h3>Strategies for an application doing software upgrade</h3>
<p>Instead of using the boot loader, an application can take into charge to upgrade the system. The application can use all services provided by the OS. The proposed solution is a stand-alone software, that follow customer rules and performs checks to determine if a software is installable, and then install the software on the desired storage.</p>
<p>The application can detect if the provided new software is suitable for the hardware, and it is can also check if the software is released by a verified authority. The range of features can grow from small system to a complex one, including the possibility to have pre- and post- install scripts, and so on.</p>
<p>Different strategies can be used, depending on the system's resources. I am listing some of them.</p> <h3>Double copy with fall-back</h3>
<p>If there is enough space on the storage to save two copies of the whole software, it is possible to guarantee that there is always a working copy even if the software update is interrupted or a power off occurs.</p>
<p>Each copy must contain the kernel, the root file system, and each further component that can be updated. It is required a mechanism to identify which version is running.</p>
<p>SWUpdate should be inserted in the application software, and the application software will trigger it when an update is required. The duty of SWUpdate is to update the stand-by copy, leaving the running copy of the software untouched.</p>
<p>A synergy with the boot loader is often necessary, because the boot loader must decide which copy should be started. Again, it must be possible to switch between the two copies. After a reboot, the boot loader decides which copy should run. [image]</p>
<p>Check the chapter about boot loader to see which mechanisms can be implemented to guarantee that the target is not broken after an update.</p>
<p>The most evident drawback is the amount of required space. The available space for each copy is less than half the size of the storage. However, an update is always safe even in case of power off.</p>
<p>This project supports this strategy. The application as part of this project should be installed in the root file system and started or triggered as required. There is no need of an own kernel, because the two copies guarantees that it is always possible to upgrade the not running copy.</p>
<p>SWUpdate will set bootloader's variable to signal the that a new image is successfully installed.</p> <h3>Single copy - running as standalone image</h3>
<p>The software upgrade application consists of kernel (maybe reduced dropping not required drivers) and a small root file system, with the application and its libraries. The whole size is much less than a single copy of the system software. Depending on set up, I get sizes from 2.5 until 8 MB for the stand-alone root file system. If the size is very important on small systems, it becomes negligible on systems with a lot of storage or big NANDs.</p>
<p>The system can be put in &quot;upgrade&quot; mode, simply signaling to the boot loader that the upgrading software must be started. The way can differ, for example setting a boot loader environment or using and external GPIO.</p>
<p>The boot loader starts &quot;SWUpdate&quot;, booting the SWUpdate kernel and the initrd image as root file system. Because it runs in RAM, it is possible to upgrade the whole storage. Differently as in the double-copy strategy, the systems must reboot to put itself in update mode.</p>
<p>This concept consumes less space in storage as having two copies, but it does not guarantee a fall-back without updating again the software. However, it can be guaranteed that the system goes automatically in upgrade mode when the productivity software is not found or corrupted, as well as when the upgrade process is interrupted for some reason. [image]</p>
<p>In fact, it is possible to consider the upgrade procedure as a transaction, and only after the successful upgrade the new software is set as &quot;boot-able&quot;. With these considerations, an upgrade with this strategy is safe: it is always guaranteed that the system boots and it is ready to get a new software, if the old one is corrupted or cannot run. With U-Boot as boot loader, SWUpdate is able to manage U-Boot's environment setting variables to indicate the start and the end of a transaction and that the storage contains a valid software. A similar feature for GRUB environment block modification as well as for EFI Boot Guard has been introduced.</p>
<p>SWUpdate is mainly used in this configuration. The recipes for Yocto generate an initrd image containing the SWUpdate application, that is automatically started after mounting the root file system. [image]</p> <h3>Something went wrong ?</h3>
<p>Many things can go wrong, and it must be guaranteed that the system is able to run again and maybe able to reload a new software to fix a damaged image. SWUpdate works together with the boot loader to identify the possible causes of failures. Currently U-Boot, GRUB, and EFI Boot Guard are supported.</p>
<p>We can at least group some of the common causes:</p> <ul> <li>damage / corrupted image during installing. SWUpdate is able to recognize it and the update process is interrupted. The old software is preserved and nothing is really copied into the target's storage.</li> <li>corrupted image in the storage (flash)</li> <li>remote update interrupted due to communication problem.</li> <li>power-failure</li>
</ul><p>SWUpdate works as transaction process. The boot loader environment variable &quot;recovery_status&quot; is set to signal the update's status to the boot loader. Of course, further variables can be added to fine tuning and report error causes. recovery_status can have the values &quot;progress&quot;, &quot;failed&quot;, or it can be unset.</p>
<p>When SWUpdate starts, it sets recovery_status to &quot;progress&quot;. After an update is finished with success, the variable is erased. If the update ends with an error, recovery_status has the value &quot;failed&quot;.</p>
<p>When an update is interrupted, independently from the cause, the boot loader recognizes it because the recovery_status variable is in &quot;progress&quot; or &quot;failed&quot;. The boot loader can then start again SWUpdate to load again the software (single-copy case) or run the old copy of the application (double-copy case).</p> <h3>Power Failure</h3>
<p>If a power off occurs, it must be guaranteed that the system is able to work again - starting again SWUpdate or restoring an old copy of the software.</p>
<p>Generally, the behavior can be split according to the chosen scenario:</p> <ul> <li>single copy: SWUpdate is interrupted and the update transaction did not end with a success. The boot loader is able to start SWUpdate again, having the possibility to update the software again.</li> <li>double copy: SWUpdate did not switch between stand-by and current copy. The same version of software, that was not touched by the update, is started again.</li>
</ul><p>To be completely safe, SWUpdate and the bootloader need to exchange some information. The bootloader must detect if an update was interrupted due to a power-off, and restart SWUpdate until an update is successful. SWUpdate supports the U-Boot, GRUB, and EFI Boot Guard bootloaders. U-Boot and EFI Boot Guard have a power-safe environment which SWUpdate is able to read and change in order to communicate with them. In case of GRUB, a fixed 1024-byte environment block file is used instead. SWUpdate sets a variable as flag when it starts to update the system and resets the same variable after completion. The bootloader can read this flag to check if an update was running before a power-off. [image]</p> <h3>What about upgrading SWUpdate itself ?</h3>
<p>SWUpdate is thought to be used in the whole development process, replacing customized process to update the software during the development. Before going into production, SWUpdate is well tested for a project.</p>
<p>If SWUpdate itself should be updated, the update cannot be safe if there is only one copy of SWUpdate in the storage. Safe update can be guaranteed only if SWUpdate is duplicated.</p>
<p>There are some ways to circumvent this issue if SWUpdate is part of the upgraded image:</p> <ul> <li>have two copies of SWUpdate</li> <li>take the risk, but have a rescue procedure using the boot loader.</li>
</ul><h3>What about upgrading the Boot loader ?</h3>
<p>Updating the boot loader is in most cases a one-way process. On most SOCs, there is no possibility to have multiple copies of the boot loader, and when boot loader is broken, the board does not simply boot.</p>
<p>Some SOCs allow one to have multiple copies of the boot loader. But again, there is no general solution for this because it is <i>very</i> hardware specific.</p>
<p>In my experience, most targets do not allow one to update the boot loader. It is very uncommon that the boot loader must be updated when the product is ready for production.</p>
<p>It is different if the U-Boot environment must be updated, that is a common practice. U-Boot provides a double copy of the whole environment, and updating the environment from SWUpdate is power-off safe. Other boot loaders can or cannot have this feature.</p> <h2>LICENSE</h2>
<p>SWUpdate is Free Software. It is copyrighted by Stefano Babic and many others who contributed code (see the actual source code and the git commit messages for details). You can redistribute SWUpdate and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation. Some files can also be distributed, at your option, under any later version of the GNU General Public License -- see individual files for exceptions.</p>
<p>To make this easier, license headers in the source files will be replaced with a single line reference to Unique License Identifiers as defined by the Linux Foundation's SPDX project [1]. Ideally, the license terms of all files in the source tree should be defined by such License Identifiers; in no case a file can contain more than one such License Identifier list.</p>
<p>We use the SPDX &lt;http://spdx.org/&gt; Unique License Identifiers (SPDX-Identifiers &lt;http://spdx.org/licenses/&gt;)</p> <h2>Licenses</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Full name</td> <td style="border-right-style: solid;">SPDX Identifier</td> <td>OSI Approved</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">GNU General Public License v2.0 &lt;http://www.gnu.org/licenses/gpl-2.0.txt&gt; only</td> <td style="border-right-style: solid;">GPL-2.0-only</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">GNU Lesser General Public License v2.1 &lt;http://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt&gt; or later</td> <td style="border-right-style: solid;">LGPL-2.1-or-later</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BSD 1-Clause &lt;http://spdx.org/licenses/BSD-1-Clause&gt; License</td> <td style="border-right-style: solid;">BSD-1-Clause</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BSD 2-Clause &lt;http://spdx.org/licenses/BSD-2-Clause&gt; License</td> <td style="border-right-style: solid;">BSD-2-Clause</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BSD 3-Clause &lt;http://spdx.org/licenses/BSD-3-Clause&gt; &quot;New&quot; or &quot;Revised&quot; License</td> <td style="border-right-style: solid;">BSD-3-Clause</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MIT &lt;https://spdx.org/licenses/MIT.html&gt; License</td> <td style="border-right-style: solid;">MIT</td> <td>Y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Creative Commons Zero 1.0 Universal (CC0 &lt;https://spdx.org/licenses/CC0-1.0.html&gt;)</td> <td style="border-right-style: solid;">CC0-1.0</td> <td>N</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Creative Commons Attribution Share Alike 4.0 &lt;https://spdx.org/licenses/CC-BY-SA-4.0.html&gt;</td> <td style="border-right-style: solid;">CC-BY-SA-4.0</td> <td>Y</td> </tr> <tr> <td style="border-right-style: solid;">ISC License (ISC &lt;https://spdx.org/licenses/ISC.html&gt;)</td> <td style="border-right-style: solid;">ISC</td> <td>Y</td> </tr>
</table> <h2>SWUPDATE: SOFTWARE UPDATE FOR EMBEDDED SYSTEM</h2> <h3>Overview</h3>
<p>This project is thought to help to update an embedded system from a storage media or from network. However, it should be mainly considered as a framework, where further protocols or installers (in SWUpdate they are called handlers) can be easily added to the application.</p>
<p>One use case is to update from an external local media, as USB-Pen or SD-Card. In this case, the update is done without any intervention by an operator: it is thought as &quot;one-key-update&quot;, and the software is started at reset simply pressing a key (or in any way that can be recognized by the target), making all checks automatically. At the end, the updating process reports only the status to the operator (successful or failed).</p>
<p>The output can be displayed on a LCD using the frame-buffer device or directed to a serial line (Linux console).</p>
<p>It is generally used in the single copy approach, running in an initrd (recipes are provided to generate with Yocto). However, it is possible to use it in a double-copy approach by use of Software collections.</p>
<p>If started for a remote update, SWUpdate starts an embedded Web-server and waits for requests. The operator must upload a suitable image, that SWUpdate checks and then install. All output is notified to the operator's browser via AJAX notifications.</p> <h3>Features</h3> <h3>General Overview</h3> <ul> <li>Install on embedded Media (eMMC, SD, Raw NAND, NOR and SPI-NOR flashes)</li> <li>check if an image is available. The image is built in a specified format (cpio) and it must contain a file describing the software that must be updated.</li> <li>SWUpdate is thought to update UBI volumes (mainly for NAND, but not only) and images on devices. Passing a whole image can still be updated as a partition on the SD card, or a MTD partition.</li> <li>new partition schema. This is bound with UBI volume. SWUpdate can recreate UBI volumes, resizing them and copying the new software.</li> <li>support for compressed images, using the xz, zlib, zstd and lz4 library. tarball (tgz file) are supported.</li> <li>support for partitioned USB-pen or unpartitioned (mainly used by Windows).</li> <li>support for updating a single file inside a filesystem. The filesystem where to put the file must be described.</li> <li>checksum for the single components of an image</li> <li>use a structured language to describe the image. This is done using the libconfig &lt;http://www.hyperrealm.com/libconfig/&gt; library as default parser, that uses a JSON-like description.</li> <li>use custom's choice for the description of the image. It is possible to write an own parser using the Lua language. An example using a XML description in Lua is provided in the examples directory.</li> <li>Support for setting / erasing U-Boot variables</li> <li>Support for setting / erasing GRUB &lt;https://www.gnu.org/software/grub/manual/html_node/Environment-block.html&gt; environment block variables</li> <li>Support for setting / erasing EFI Boot Guard &lt;https://github.com/siemens/efibootguard&gt; variables</li> <li>Support for pre and post update commands run before the update starts processing data and after the update has finished successfully.</li> <li>Support for lua hooks, executed before any handler runs.</li> <li>Support for preinstall scripts. They run after streamed handlers have handled their data, and before regular handlers.</li> <li>Support for postinstall scripts. They run after updating the images.</li> <li>Network installer using an embedded Web-server (Mongoose Server was chosen, in the version under Lua license). A different Web-server can be used.</li> <li></li>
</ul> <dl> 
<dt><b>Multiple interfaces for getting software</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>local Storage: USB, SD, UART,..</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>OTA / Remote</b></dt> 

</dl> <ul> <li>integrated Web-Server</li> <li>pulling from remote Server (HTTP, HTTPS, ..)</li> <li>using a Backend. SWUpdate is open to talk with back end servers for rolling out software updates. Current version supports the hawkBit server, but other backend can be added.</li>
</ul>
<ul> <li>Can be configured to check for compatibility between software and hardware revisions. The software image must contain an entry declaring on which HW revision the software is allowed to run. SWUpdate refuses to install if the compatibility is not verified.</li> <li>support for image extraction. A manufacturer can require to have a single image that contains the software for more as one device. This simplifies the manufacturer's management and reduces their administrative costs having a single software product. SWUpdate receives the software as stream without temporary storing, and extracts only the required components for the device to be installed.</li> <li>allow custom handlers for installing FPGA firmware, micro-controller firmware via custom protocols.</li> <li>Features are enabled / disabled using &quot;make menuconfig&quot;. (Kbuild is inherited from busybox project)</li> <li>Images are authenticated and verified before installing</li> <li>Power-Off safe</li>
</ul><h3>Single image delivery</h3>
<p>The main concept is that the manufacturer delivers a single big image. All single images are packed together (cpio was chosen for its simplicity and because can be streamed) together with an additional file (sw-description), that contains meta information about each single image.</p>
<p>The format of sw-description can be customized: SWUpdate can be configured to use its internal parser (based on libconfig), or calling an external parser in Lua. [image]</p>
<p>Changing the rules to accept images with an external parser, let to extend to new image types and how they are installed. In fact, the scope of the parser is to retrieve which single images must be installed and how. SWUpdate implements &quot;handlers&quot; to install a single image: there are handlers to install images into UBI volumes, or to a SD card, a CFI Flash, and so on. It is then easy to add an own handler if a very special installer is required.</p>
<p>For example we can think at a project with a main processor and one or several micro-controllers. Let's say for simplicity that the main processor communicates with the micro-controllers via UARTS using a proprietary protocol. The software on the micro-controllers can be updated using the proprietary protocol.</p>
<p>It is possible to extend SWUpdate writing a handler, that implements the part of the proprietary protocol to perform the upgrade on the micro-controller. The parser must recognize which image must be installed with the new handler, and SWUpdate will call the handler during the installation process.</p> <h3>Streaming feature</h3>
<p>SWUpdate is thought to be able to stream the received image directly into the target, without any temporary copy. In fact, the single installer (handler) receive as input the file descriptor set at the beginning of the image that must be installed.</p>
<p>The feature can be set on image basis, that means that a user can decide which partial images should be streamed. If not streamed (see installed-directly flag), files are temporary extracted into the directory pointed to by the environment variable <b>TMPDIR</b> with <b>/tmp</b> as fall-back if <b>TMPDIR</b> is not set. Of course, by streaming it is not possible to make checks on the whole delivered software before installing. The temporary copy is done only when updated from network. When the image is stored on an external storage, there is no need of that copy.</p> <h3>Images fully streamed</h3>
<p>In case of remote update, SWUpdate extracts relevant images from the stream and copies them into the directory pointed to by the environment variable <b>TMPDIR</b> (if unset, to <b>/tmp</b>) before calling the handlers. This guarantee that an update is initiated only if all parts are present and correct. However, on some systems with less resources, the amount of RAM to copy the images could be not enough, for example if the filesystem on an attached SD Card must be updated. In this case, it will help if the images are installed directly as stream by the corresponding handler, without temporary copies. Not all handlers support to stream directly into the target. Streaming with zero-copy is enabled by setting the flag &quot;installed-directly&quot; in the description of the single image.</p> <h3>Configuration and Build</h3> <h3>Requirements</h3>
<p>There are only a few libraries strictly required to compile SWUpdate:</p> <ul> <li><b>zlib</b> (&lt;https://www.zlib.net&gt;)</li> <li><b>libubootenv</b> for U-Boot environment support (&lt;https://github.com/sbabic/libubootenv&gt;)</li> <li><b>json-c</b> for parsing JSON (&lt;https://github.com/json-c/json-c&gt;)</li>
</ul><p>Further library dependencies may be required when activating more SWUpdate features, see the next section on Configuring SWUpdate.</p> <h3>Configuring SWUpdate</h3>
<p>SWUpdate is configurable via <b>make menuconfig</b>. A small footprint is realized, e.g., by using the internal parser and disabling the web server. Every option has a small help describing its usage. In the default configuration, many options are already activated.</p>
<p>To configure the options:</p> 
<pre>make menuconfig
</pre>
<h3>Building</h3>
<p>To cross-compile, set the <b>CC</b> and <b>CXX</b> variables before running make. It is also possible to set the cross-compiler prefix as option with <b>make menuconfig</b>. Then, generate the code by running</p> 
<pre>make
</pre>
<p>The result is the binary <b>swupdate</b>. Notably, the <b>tools/swupdate-progress</b> binary is built as well. It is an example of how to build your own interface to SWUpdate to, e.g., show a progress bar on an HMI. This example simply prints on the console the current status of the update and, more importantly, reboots the machine after successful installation.</p> <h3>Building with Yocto</h3>
<p>See the corresponding chapter meta-swupdate: building with Yocto on how to build SWUpdate in Yocto.</p> <h3>Distribution Packages</h3>
<p>SWUpdate is thought for Embedded Systems and building in an embedded distribution is the primary use case. But apart from the most used build systems for embedded systems like Yocto or Buildroot, in some cases, a standard Linux distro is used. SWUpdate is currently packaged for</p> <ul> <li>Debian &lt;https://packages.debian.org/search?searchon=names&amp;keywords=swupdate&gt;</li> <li>Ubuntu &lt;https://packages.ubuntu.com/search?keywords=swupdate&gt;</li>
</ul><p>Refer to the distribution source package and build system on how to build a package from source.</p> <h3>Running SWUpdate</h3> <h3>What is expected from a SWUpdate run</h3>
<p>The whole update process can be seen as a set of pipelines. The incoming stream (the SWU file) is processed by each pipe and passed to the next step. First, the SWU is streamed from one of the interfaces : local (USB, filesystem), Webserver, suricatta (one of the backend), etc. The incoming SWU is forwarded to the installer to be examined and installed. A run of SWUpdate consists mainly of the following steps:</p> <ul> <li>extracts sw-description from the stream and verifies it It parses sw-description creating a raw description in RAM about the activities that must be performed.</li> <li>if Signed Images is activated, extracts sw-description.sig and validate sw-description.</li> <li>check for hardware-software compatibility, if any, reading hardware revision from hardware and matching with the table in sw-description.</li> <li>Parse sw-description to determine which artefacts in the incoming SWU are required. Not required artifacts are simply skipped. If an &quot;embedded-script&quot; is defined, it is executed at this point before parsing files. If &quot;hooks&quot; are defined, they are executed as each file is parsed, even if they will be skipped. At the end of the parsing, SWUpdate builds an internal mapping for each artifact to recognize which handler should be called for each of them.</li> <li>runs the pre update command, if set</li> <li>runs partition handlers, if required.</li> <li></li>
</ul> <dl> 
<dt><b>reads through the cpio archive one file at a time and either:</b></dt> 

</dl> <ul> <li>execute handlers directly consuming the data stream for each file marked as &quot;installed-directly&quot;. Note that in this case a cpio checksum is not verified while a sha256 checksum (<b>CONFIG_HASH_VERIFY</b>) is if the file has it set in <b>sw-description</b> or when signed images are used.</li> <li>copy other files to a temporary location while checking checksums, stopping if there was a mismatch.</li>
</ul>
<ul> <li>iterates through all <i>scripts</i> and call the corresponding handler for pre-install scripts. Please note: if artifacts are streamed, they will be extracted before this runs. If earlier execution is required, please use the &quot;embedded-script&quot; or hooks features to ensure code is run before installation takes place.</li> <li>iterates through all <i>images</i> and call the corresponding handler for installing on target.</li> <li>iterates through all <i>files</i> and call the corresponding handler for installing on target.</li> <li>iterates through all <i>scripts</i> and call the corresponding handler for post-install scripts</li> <li>iterates through all <i>bootenv</i> and updates the bootloader environment.</li> <li>reports the status to the operator through the notification interface (logging, traces) and through the progress interface.</li> <li>runs the post update command, if set.</li>
</ul><p>The first step that fails, stops the entire procedure and an error is reported.</p>
<p>To start SWUpdate expecting the image from a file:</p> 
<pre>swupdate -i &lt;filename&gt;
</pre>
<p>To start with the embedded web server:</p> 
<pre>swupdate -w &quot;&lt;web server options&gt;&quot;
</pre>
<p>The main important parameters for the web server are &quot;document-root&quot; and &quot;port&quot;.</p> 
<pre>swupdate -w &quot;--document-root ./www --port 8080&quot;
</pre>
<p>The embedded web server is taken from the Mongoose project.</p>
<p>The list of available options (depending on activated features) is shown with:</p> 
<pre>swupdate -h
</pre>
<p>This uses as website the pages delivered with the code. Of course, they can be customized and replaced. The website uses AJAX to communicate with SWUpdate, and to show the progress of the update to the operator.</p>
<p>The default port of the Web-server is 8080. You can then connect to the target with:</p> 
<pre>http://&lt;target_ip&gt;:8080
</pre>
<p>If it works, the start page should be displayed as in next figure. [image]</p>
<p>If a correct image is downloaded, SWUpdate starts to process the received image. All notifications are sent back to the browser. SWUpdate provides a mechanism to send to a receiver the progress of the installation. In fact, SWUpdate takes a list of objects that registers itself with the application and they will be informed any time the application calls the notify() function. This allows also for self-written handlers to inform the upper layers about error conditions or simply return the status. It is then simply to add own receivers to implement customized way to display the results: displaying on a LCD (if the target has one), or sending back to another device via network. An example of the notifications sent back to the browser is in the next figure: [image]</p>
<p>Software collections can be specified by passing <i>--select</i> command line option. Assuming <i>sw-description</i> file contains a collection named <i>stable</i>, with <i>alt</i> installation location, <i>SWUpdate</i> can be called like this:</p> 
<pre>swupdate --select stable,alt
</pre>
<h3>Command line parameters</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-f &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>SWUpdate configuration file to use. See <b>examples/configuration/swupdate.cfg</b> in the source code for details.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-b &lt;string&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_UBIATTACH is set. It allows one to blacklist MTDs when SWUpdate searches for UBI volumes. Example: U-Boot and environment in MTD0-1: <b>swupdate -b &quot;0 1&quot;</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-B &lt;loader&gt;</td> <td style="border-right-style: solid;">string</td> <td>Override the default bootloader interface to use <b>loader</b> instead.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-e &lt;sel&gt;</td> <td style="border-right-style: solid;">string</td> <td><b>sel</b> is in the format &lt;software&gt;,&lt;mode&gt;. It allows one to find a subset of rules in the sw-description file. With it, multiple rules are allowed. One common usage is in case of the dual copy approach. Example: -e &quot;stable, copy1&quot; ==&gt; install on copy1 -e &quot;stable, copy2&quot; ==&gt; install on copy2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 --excluded &lt;sel&gt; 168u</td> <td style="border-right-style: solid;">string</td> <td><b>sel</b> is in the format &lt;software&gt;,&lt;mode&gt;. It sets a blacklist of selections that cannot be used for an update. Selections can be activated not only with -e, but also via IPC. Multiple --excluded are allowed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-h</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Run usage with help.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-k &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_SIGNED is set. Filename with the public key.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-K &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available on CONFIG_ENCRYPTED_IMAGES set. Filename with the symmetric key to be used for decryption.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--cert-purpose &lt;purpose&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_SIGNED_IMAGES is set. Set expected certificate purpose.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--forced-signer-name &lt;cn&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_SIGNED_IMAGES is set. Set expected common name of signer certificate.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--ca-path &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_SIGNED_IMAGES is set. Path to the Certificate Authority (PEM).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--get-root</td> <td style="border-right-style: solid;"></td> <td>Detect and print the root device and exit</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--get-emmc- boot &lt;device&gt;</td> <td style="border-right-style: solid;"></td> <td>If devic eis an eMMC, reads the CSD register and detect from which boot device has booted (mmcblkXboot0 or mmxblkXboot1)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-l &lt;level&gt;</td> <td style="border-right-style: solid;">int</td> <td>Set loglevel.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-L</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Send LOG output to syslog (local).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-i &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Run SWUpdate with a local .swu file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-n</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Run SWUpdate in dry-run mode.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-N &lt;version&gt;</td> <td style="border-right-style: solid;">string</td> <td>The minimum required version of software. This will be checked with the version of new software and forbids downgrading. Version consists of either 4 numbers (major.minor.rev.build with each field in the range 0..65535) or it is a semantic version.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 -m<b> ax-version &lt;version&gt; 168u</b></td> <td style="border-right-style: solid;">string</td> <td>The maximum required version of software. This will be checked with the version of new software. Version consists of either 4 numbers (major.minor.rev.build with each field in the range 0..65535) or it is a semantic version.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-R &lt;version&gt;</td> <td style="border-right-style: solid;">string</td> <td>The current installed version of software. This will be checked with the version of new software and forbids reinstalling.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-o &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Save the stream (SWU) to a file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-s &lt;file&gt;</td> <td style="border-right-style: solid;">string</td> <td>Save installed version info to a file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-v</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Activate verbose output.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-M</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Disable setting the bootloader transaction marker.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-m</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Disable setting the update state in the bootloader.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-w &lt;parms&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_WEBSERVER is set. Start internal webserver and pass to it a command line string.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-d &lt;parms&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_DOWNLOAD is set. Start internal downloader client and pass to it a command line string. See below the internal command line arguments for the downloader.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-u &lt;parms&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available if CONFIG_SURICATTA is set. Start internal suricatta client daemon and pass to it a command line string. See below the internal command line arguments for suricatta.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-H &lt;board:rev&gt;</td> <td style="border-right-style: solid;">string</td> <td>Available on CONFIG_HW_COMPATIBILITY set. Set board name and hardware revision.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-c</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Check <b>*.swu</b> file. It ensures that files referenced in sw-description are present. Usage: <b>swupdate -c -i &lt;file&gt;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-P &lt;cmd&gt;</td> <td style="border-right-style: solid;">string</td> <td>Execute pre-update command.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-p &lt;cmd&gt;</td> <td style="border-right-style: solid;">string</td> <td>Execute post-update command.</td> </tr> <tr> <td style="border-right-style: solid;">-q &lt;sel&gt;</td> <td style="border-right-style: solid;">string</td> <td>0.0 List for software images set and source that are accepted via IPC Ex.: stable,main it can be set multiple times 168u</td> </tr>
</table> <h3>Crypto selection parameters</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 --digest-provider &lt;provider&gt; 168u</td> <td style="border-right-style: solid;">string</td> <td>Select the implementation for signature verification. The list of implementation is written at start. Examples: opensslCMS opensslRSA, etc.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 --decrpyt-provider &lt;provider&gt; 168u</td> <td style="border-right-style: solid;">string</td> <td>Select the implementation for decryption The list of implementation is written at start. Examples: openssl wolfssl, etc.</td> </tr> <tr> <td style="border-right-style: solid;">0.0 --hash-provider &lt;provider&gt; 168u</td> <td style="border-right-style: solid;">string</td> <td>Select the implementation for hash computation. The list of implementation is written at start. Examples: openssl</td> </tr>
</table> <h3>Downloader command line parameters</h3>
<p>Example: <b>swupdate -d &quot;-u example.com&quot;</b></p>
<p>Mandatory arguments are marked with '*':</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-u &lt;url&gt;</td> <td style="border-right-style: solid;">string</td> <td>* This is the URL where new software is pulled. URL is a link to a valid .swu image</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-r &lt;retries&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Number of retries before a download is considered broken. With &quot;-r 0&quot;, SWUpdate will not stop until a valid software is loaded.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-w &lt;retrywait&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Time to wait prior to retry and resume a download (default: 5s).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-t &lt;timeout&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Timeout for connection lost downloader or Webserver</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-a &lt;usr:pwd&gt;</td> <td style="border-right-style: solid;">string</td> <td>Send user and password for Basic Auth</td> </tr> <tr> <td style="border-right-style: solid;">-n &lt;value&gt;</td> <td style="border-right-style: solid;">string</td> <td>Maximum download speed to be used. Value be specified in kB/s, B/s, MB/s or GB/s. Examples: -n 100k : Set limit to 100 kB/s. -n 500 : Set limit to 500 B/s. -n 2M : Set limit to 1 M/s. -n 1G : Set limit to 1 G/s.</td> </tr>
</table> <h3>Suricatta command line parameters</h3>
<p>Example: <b>swupdate -u &quot;-t default -u localhost:8080 -i 1B7&quot;</b></p>
<p>Note that different suricatta modules may have different parameters. The below listed options are for SWUpdate's hawkBit support.</p>
<p>Mandatory arguments are marked with '*':</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-t &lt;tenant&gt;</td> <td style="border-right-style: solid;">string</td> <td>* Set hawkBit tenant ID for this device.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-u &lt;url&gt;</td> <td style="border-right-style: solid;">string</td> <td>* Host and port of the hawkBit instance, e.g., localhost:8080</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-i &lt;id&gt;</td> <td style="border-right-style: solid;">integer</td> <td>* The device ID to communicate to hawkBit.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-c &lt;confirm&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Confirm update status to server: 1=AGAIN, 2=SUCCESS, 3=FAILED</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-x</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Do not abort on flawed server certificates.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-p &lt;polldelay&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Delay in seconds between two hawkBit poll operations (default: 45s).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-r &lt;retry&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Resume and retry interrupted downloads (default: 5 tries).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-w &lt;retrywait&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Time to wait prior to retry and resume a download (default: 5s).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-y &lt;proxy&gt;</td> <td style="border-right-style: solid;">string</td> <td>Use proxy. Either give proxy URL, else {http,all}_proxy env is tried.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-k &lt;targettoken&gt;</td> <td style="border-right-style: solid;">string</td> <td>Set target token.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-g &lt;gatewaytoken&gt;</td> <td style="border-right-style: solid;">string</td> <td>Set gateway token.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-f &lt;interface&gt;</td> <td style="border-right-style: solid;">string</td> <td>Set the network interface to connect to hawkBit.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-e</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Daemon enabled at startup (default).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-d</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Daemon disabled at startup.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--disable-token-for-dwl</td> <td style="border-right-style: solid;">0.0 • 2 168u</td> <td>Do not send authentication header when downloading SWU.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--cache-file</td> <td style="border-right-style: solid;">string</td> <td>This allows one to resume an update after a power cut. If the SWU is saved in a file, SWUpdate can reuse the file and download just the remaining part of the SWU.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-m &lt;seconds&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Delay in seconds between re-trying to send initial feedback specified with &quot;-c&quot; option. Default value is 10 seconds. If Suricatta is started with initial state of STATE_WAIT (&quot;-c 6&quot;), this value is ignored.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-s &lt;seconds&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Connection timeout to use in seconds. If user doesn't set this option, default libcurl connection timeout value of 300 seconds is used. NOTE: it is not possible for Suricatta to respond to external program API requests during this period - adapt this value to your use case!</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-a &lt;name&gt; &lt;value&gt;</td> <td style="border-right-style: solid;">strings</td> <td>Custom HTTP header with given name and value to be sent with every HTTP request made.</td> </tr> <tr> <td style="border-right-style: solid;">-n &lt;value&gt;</td> <td style="border-right-style: solid;">string</td> <td>Maximum download speed to be used. Value be specified in kB/s, B/s, MB/s or GB/s. Examples: -n 100k : Set limit to 100 kB/s. -n 500 : Set limit to 500 B/s. -n 2M : Set limit to 1 M/s. -n 1G : Set limit to 1 G/s.</td> </tr>
</table> <h3>Webserver command line parameters</h3>
<p>Example: <b>swupdate -w &quot;-r /www -p 8080&quot;</b></p>
<p>Arguments only available with Mongoose are marked with '#'. Mandatory arguments are marked with '*':</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-r &lt;document root&gt;</td> <td style="border-right-style: solid;">string</td> <td>* Path where the web app is stored.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-p &lt;port&gt;</td> <td style="border-right-style: solid;">integer</td> <td>* TCP port to be listened if not set, 8080 is used</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-s &lt;ssl&gt;</td> <td style="border-right-style: solid;"></td> <td>* Enable SSL support. Note: it must be configured with CONFIG_MONGOOSESSL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--ssl-cert &lt;cert&gt;</td> <td style="border-right-style: solid;">string</td> <td>Path to the certificate to present to clients</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-K &lt;key&gt;</td> <td style="border-right-style: solid;">string</td> <td>Path to key corresponding to ssl certificate</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-t &lt;timeout&gt;</td> <td style="border-right-style: solid;">integer</td> <td>Timeout to consider a connection lost if clients stops to send data. If hit, an update is aborted. Default=0 (unlimited)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">--auth-domain &lt;string&gt;</td> <td style="border-right-style: solid;">string</td> <td># Set authentication domain Default: none</td> </tr> <tr> <td style="border-right-style: solid;">0.0 --global-auth-file &lt;string&gt; 168u</td> <td style="border-right-style: solid;">string</td> <td># Set authentication file if any Default: none</td> </tr>
</table> <h3>systemd Integration</h3>
<p>SWUpdate has optional systemd &lt;https://www.freedesktop.org/wiki/Software/systemd/&gt; support via the compile-time configuration switch <b>CONFIG_SYSTEMD</b>. If enabled, SWUpdate signals systemd about start-up completion and can make optional use of systemd's socket-based activation feature.</p>
<p>A sample systemd service unit file <b>/etc/systemd/system/swupdate.service</b> may look like the following starting SWUpdate in suricatta daemon mode:</p> 
<pre>[Unit]
Description=SWUpdate daemon
Documentation=https://github.com/sbabic/swupdate
Documentation=https://sbabic.github.io/swupdate
[Service]
Type=notify
RuntimeDirectory=swupdate
RuntimeDirectoryPreserve=yes
ExecStart=/usr/bin/swupdate -u '-t default -u http://localhost -i 25'
[Install]
WantedBy=multi-user.target
</pre>
<p>Started via <b>systemctl start swupdate.service</b>, SWUpdate (re)creates its sockets on startup. For using socket-based activation, an accompanying systemd socket unit file <b>/etc/systemd/system/swupdate.socket</b> is required:</p> 
<pre>[Unit]
Description=SWUpdate socket listener
Documentation=https://github.com/sbabic/swupdate
Documentation=https://sbabic.github.io/swupdate
[Socket]
ListenStream=/run/swupdate/sockinstctrl
ListenStream=/run/swupdate/swupdateprog
[Install]
WantedBy=sockets.target
</pre>
<p>On <b>swupdate.socket</b> being started, systemd creates the socket files and hands them over to SWUpdate when it starts. So, for example, when talking to <b>/run/swupdate/swupdateprog</b>, systemd starts <b>swupdate.service</b> and hands-over the socket files. The socket files are also handed over on a &quot;regular&quot; start of SWUpdate via <b>systemctl start swupdate.service</b>.</p>
<p>Note, that all dependent services need to access the swupdate sockets via the paths specified in the <b>swupdate.socket</b> systemd unit.</p> <h3>Changes in boot-loader code</h3>
<p>The SWUpdate consists of kernel and a root filesystem (image) that must be started by the boot-loader. In case using U-Boot, the following mechanism can be implemented:</p> <ul> <li>U-Boot checks if a sw update is required (check gpio, serial console, etc.).</li> <li>the script &quot;altbootcmd&quot; sets the rules to start SWUpdate</li> <li>in case SWUpdate is required, U-boot run the script &quot;altbootcmd&quot;</li>
</ul><p>Is it safe to change U-Boot environment ? Well, it is, but U-Boot must be configured correctly. U-Boot supports two copies of the environment to be power-off safe during an environment update. The board's configuration file must have defined CONFIG_ENV_OFFSET_REDUND or CONFIG_ENV_ADDR_REDUND. Check in U-Boot documentation for these constants and how to use them.</p>
<p>There are a further enhancement that can be optionally integrated into U-boot to make the system safer. The most important I will suggest is to add support for boot counter in U-boot (documentation is in U-Boot docs). This allows U-Boot to track for attempts to successfully run the application, and if the boot counter is greater as a limit, can start automatically SWUpdate to replace a corrupt software.</p>
<p>GRUB by default does not support double copies of environment as in case of U-Boot. This means that there is possibility that environment block get's corrupted when power-off occurs during environment update. To minimize the risk, we are not modifying original environment block. Variables are written into temporary file and after successful operation rename instruction is called.</p> <h3>Image File Format</h3>
<p>SWUpdate uses cpio as image file format because it is a simple, well-established, and streamable format. More specifically, the <i>New ASCII</i> format (header magic number <b>070701</b>) and the <i>New CRC</i> format (header magic number <b>070702</b>) are supported. Both formats are essentially equivalent with the New CRC format additionally having set the cpio header field <b>check</b> to the least-significant 32 bits of the sum of all (unsigned) data bytes. This checksum is verified by SWUpdate for artifacts copied to a temporary location as well as for skipped artifacts. It is not verified for artifacts marked <b>installed-directly</b>, which are directly streamed to their handler -- use sha256 verification (<b>CONFIG_HASH_VERIFY</b>) for ensuring the integrity of those. If this verification fails, SWUpdate yields an error like the following:</p> 
<pre>Checksum WRONG ! Computed 0xfa11ed00, it should be 0xffffffff
</pre>
<p>Note that there's artifact sha256 verification available (see <b>CONFIG_HASH_VERIFY</b>) which is recommended over relying on cpio's checksum facility, in particular for artifacts marked <b>installed-directly</b> for which cpio checksums are not verified.</p>
<p>For both cpio formats, the New ASCII as well as the New CRC format, the cpio file size is limited to 32 Bit, i.e., 4 GB.</p> <h3>Building a single image</h3>
<p>cpio is used as container format because of its simplicity and its ability to be streamed. The meta information file <b>sw-description</b> (default, see <b>CONFIG_SETSWDESCRIPTION</b>) describing the images in the container must be the first file in the cpio archive. The images follow it, in any order.</p>
<p>To produce an image, a script like the following can be used:</p> 
<pre>CONTAINER_VER=&quot;1.0&quot;
PRODUCT_NAME=&quot;my-software&quot;
FILES=&quot;sw-description image1.ubifs  \
       image2.gz.u-boot uImage.bin myfile sdcard.img&quot;
for i in $FILES;do
        echo $i;done | cpio -ov -H crc &gt;  ${PRODUCT_NAME}_${CONTAINER_VER}.swu
</pre>
<p>Alternatively, swugenerator &lt;https://github.com/sbabic/swugenerator/&gt; may be used to generate the image.</p>
<p>The generated image can be checked by running the following command:</p> 
<pre>swupdate -c -i my-software_1.0.swu
</pre>
<h3>Support of compound image</h3>
<p>A single image can be built automatically inside Yocto. meta-swupdate &lt;https://github.com/sbabic/meta-swupdate&gt; extends the classes with the <b>swupdate</b> class. A recipe should inherit it and add an own <b>sw-description</b> file to generate the image.</p>
<p>Alternatively, swugenerator &lt;https://github.com/sbabic/swugenerator/&gt; may be used to generate compound images outside Yocto.</p> <h2>UPDATE STRATEGY EXAMPLES</h2>
<p>SWUpdate is a building block and it allows one to design and implementing its own update strategy. Even if many projects have common ways for updating, it is possible to high customize the update for each project. The most common strategies (single-copy and dual-copy) were already described at the beginning of this documentation and of course are well supported in SWUpdate.</p> <h3>Single copy - running as standalone image</h3>
<p>See Single copy - running as standalone image.</p> <h3>Double copy with fall-back</h3>
<p>See Double copy with fall-back.</p> <h3>Combine double-copy with rescue system</h3>
<p>This provides a recovery procedure to cover update failure in severe cases when software is damaged. In case none of the copy can be started, the bootloader will start the rescue system (possibly stored on another storage as the main system) to try to rescue the board. [image]</p>
<p>The rescue system can be updated as well during a standard update.</p> <h3>Split system update with application update</h3>
<p>Updating a whole image is quite straightforward, but this means to transfer bigger amount of data if just a few files are updated. It is possible to split the update in several smaller parts to reduce the transfer size. This requires a special care to take care of compatibility between system and application, that can be solved with customized Lua scripts in the sw-description file. SWUpdate supports versioning for each artefact, and anyone can add own rules to verify compatibility between components. [image]</p> <h3>Configuration update</h3>
<p>Thought to update the software, SWUpdate can be used to install configuration data as well. Build system can create configuration SWU with files / data for the configuration of the system. There is no requirements what these SWU should contains - it is duty of the integrator to build them and make them suitable for his own project. Again, configuration data can be updated as separate process using one of the above scenarios.</p> <h2>SWUPDATE: SYNTAX AND TAGS WITH THE DEFAULT PARSER</h2> <h3>Introduction</h3>
<p>SWUpdate uses the library &quot;libconfig&quot; as default parser for the image description. However, it is possible to extend SWUpdate and add an own parser, based on a different syntax and language as the one supported by libconfig. In the examples directory there is the code for a parser written in Lua, with the description in XML.</p>
<p>Using the default parser, sw-description follows the syntax rules described in the libconfig manual. Please take a look at &lt;http://www.hyperrealm.com/libconfig/libconfig_manual.html&gt; for an explanation of basic types. The whole description must be contained in the sw-description file itself: using of the #include directive is not allowed by SWUpdate.</p>
<p>The following example explains the implemented tags:</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        description = &quot;Firmware update for XXXXX Project&quot;;
        hardware-compatibility: [ &quot;1.0&quot;, &quot;1.2&quot;, &quot;1.3&quot;];
        /* partitions tag is used to resize UBI partitions */
        partitions: ( /* UBI Volumes */
                {
                        name = &quot;rootfs&quot;;
                        device = &quot;mtd4&quot;;
                        size = 104896512; /* in bytes */
                },
                {
                        name = &quot;data&quot;;
                        device = &quot;mtd5&quot;;
                        size = 50448384; /* in bytes */
                }
        );
        images: (
                {
                        filename = &quot;rootfs.ubifs&quot;;
                        volume = &quot;rootfs&quot;;
                },
                {
                        filename = &quot;swupdate.ext3.gz.u-boot&quot;;
                        volume = &quot;fs_recovery&quot;;
                },
                {
                        filename = &quot;sdcard.ext3.gz&quot;;
                        device = &quot;/dev/mmcblk0p1&quot;;
                        compressed = &quot;zlib&quot;;
                },
                {
                        filename = &quot;bootlogo.bmp&quot;;
                        volume = &quot;splash&quot;;
                },
                {
                        filename = &quot;uImage.bin&quot;;
                        volume = &quot;kernel&quot;;
                },
                {
                        filename = &quot;fpga.txt&quot;;
                        type = &quot;fpga&quot;;
                },
                {
                        filename = &quot;bootloader-env&quot;;
                        type = &quot;bootloader&quot;;
                }
        );
        files: (
                {
                        filename = &quot;README&quot;;
                        path = &quot;/README&quot;;
                        device = &quot;/dev/mmcblk0p1&quot;;
                        filesystem = &quot;vfat&quot;;
                }
        );
        scripts: (
                {
                        filename = &quot;erase_at_end&quot;;
                        type = &quot;lua&quot;;
                },
                {
                        filename = &quot;display_info&quot;;
                        type = &quot;lua&quot;;
                }
        );
        bootenv: (
                {
                        name = &quot;vram&quot;;
                        value = &quot;4M&quot;;
                },
                {
                        name = &quot;addfb&quot;;
                        value = &quot;setenv bootargs ${bootargs} omapfb.vram=1:2M,2:2M,3:2M omapdss.def_disp=lcd&quot;;
                }
        );
}
</pre>
<p>The first tag is &quot;software&quot;. The whole description is contained in this tag. It is possible to group settings per device by using Board specific settings.</p> <h3>Handling configuration differences</h3>
<p>The concept can be extended to deliver a single image containing the release for multiple devices. Each device has its own kernel, dtb, and root filesystem, or they can share some parts.</p>
<p>Currently this is managed (and already used in a real project) by writing an own parser, that checks which images must be installed after recognizing which is the device where software is running.</p>
<p>Because the external parser can be written in Lua and it is completely customizable, everybody can set his own rules. For this specific example, the sw-description is written in XML format, with tags identifying the images for each device. To run it, the liblxp library is needed.</p> 
<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;software version=&quot;1.0&quot;&gt;
  &lt;name&gt;Update Image&lt;/name&gt;
  &lt;version&gt;1.0.0&lt;/version&gt;
  &lt;description&gt;Firmware for XXXXX Project&lt;/description&gt;
  &lt;images&gt;
    &lt;image device=&quot;firstdevice&quot; version=&quot;0.9&quot;&gt;
      &lt;stream name=&quot;dev1-uImage&quot; type=&quot;ubivol&quot; volume=&quot;kernel&quot; /&gt;
      &lt;stream name=&quot;dev1.dtb&quot; type=&quot;ubivol&quot; volume=&quot;dtb&quot; /&gt;
      &lt;stream name=&quot;dev1-rootfs.ubifs&quot; type=&quot;ubivol&quot; volume=&quot;rootfs&quot;/&gt;
      &lt;stream name=&quot;dev1-uboot-env&quot; type=&quot;uboot&quot; /&gt;
      &lt;stream name=&quot;raw_vfat&quot; type=&quot;raw&quot; dest=&quot;/dev/mmcblk0p4&quot; /&gt;
      &lt;stream name=&quot;sdcard.lua&quot; type=&quot;lua&quot; /&gt;
    &lt;/image&gt;
    &lt;image device=&quot;seconddevice&quot; version=&quot;0.9&quot;&gt;
      &lt;stream name=&quot;dev2-uImage&quot; type=&quot;ubivol&quot; volume=&quot;kernel&quot; /&gt;
      &lt;stream name=&quot;dev2.dtb&quot; rev=&quot;0.9&quot; type=&quot;ubivol&quot; volume=&quot;dtb&quot; /&gt;
      &lt;stream name=&quot;dev2-rootfs.ubifs&quot; type=&quot;ubivol&quot; volume=&quot;rootfs&quot;/&gt;
    &lt;/image&gt;
  &lt;/images&gt;
&lt;/software&gt;
</pre>
<p>The parser for this is in the /examples directory. By identifying which is the running device, the parser return a table containing the images that must be installed and their associated handlers. By reading the delivered image, SWUpdate will ignore all images that are not in the list processed by the parser. In this way, it is possible to have a single delivered image for the update of multiple devices.</p>
<p>Multiple devices are supported by the default parser, too.</p> 
<pre>software =
{
    version = &quot;0.1.0&quot;;
    target-1 = {
            images: (
                    {
                            ...
                    }
            );
    };
    target-2 = {
            images: (
                    {
                            ...
                    }
            );
    };
}
</pre>
<p>In this way, it is possible to have a single image providing software for each device you have.</p>
<p>By default, the hardware information is extracted from <i>/etc/hwrevision</i> file. The file should contain a single line in the following format:</p> <p>&lt;boardname&gt; &lt;revision&gt;</p><p>Where:</p> <ul> <li><i>&lt;revision&gt;</i> will be used for matching with hardware compatibility list</li> <li><i>&lt;boardname&gt;</i> can be used for grouping board specific settings</li>
</ul><h3>Software collections</h3>
<p>Software collections and operation modes can be used to implement a dual copy strategy. The simplest case is to define two installation locations for the firmware image and call <i>SWUpdate</i> selecting the appropriate image.</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        stable = {
                copy-1: {
                        images: (
                        {
                                device = &quot;/dev/mtd4&quot;
                                ...
                        }
                        );
                }
                copy-2: {
                        images: (
                        {
                                device = &quot;/dev/mtd5&quot;
                                ...
                        }
                        );
                }
        };
}
</pre>
<p>In this way it is possible to specify that <i>copy-1</i> gets installed to <i>/dev/mtd4</i>, while <i>copy-2</i> to <i>/dev/mtd5</i>. By properly selecting the installation locations, <i>SWUpdate</i> will update the firmware in the other slot.</p>
<p>The method of image selection is out of the scope of SWUpdate and user is responsible for calling <i>SWUpdate</i> passing proper settings.</p> <h3>Priority finding the elements in the file</h3>
<p>SWUpdate search for entries in the sw-description file according to the following priority:</p> <dl> 
<dt>1.</dt> 
<dd>Try &lt;boardname&gt;.&lt;selection&gt;.&lt;mode&gt;.&lt;entry&gt;</dd> 
<dt>2.</dt> 
<dd>Try &lt;selection&gt;.&lt;mode&gt;.&lt;entry&gt;</dd> 
<dt>3.</dt> 
<dd>Try &lt;boardname&gt;.&lt;entry&gt;</dd> 
<dt>4.</dt> 
<dd>Try &lt;entry&gt;</dd>
</dl><p>Take an example. The following sw-description describes the release for a set of boards.</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        myboard = {
            stable = {
                copy-1: {
                        images: (
                        {
                                device = &quot;/dev/mtd4&quot;
                                ...
                        }
                        );
                }
                copy-2: {
                        images: (
                        {
                                device = &quot;/dev/mtd5&quot;
                                ...
                        }
                        );
                }
            }
        }
        stable = {
            copy-1: {
                  images: (
                      {
                           device = &quot;/dev/mtd6&quot;
                                ...
                      }
                   );
            }
            copy-2: {
                   images: (
                   {
                           device = &quot;/dev/mtd7&quot;
                                ...
                   }
                   );
            }
        }
}
</pre>
<p>On <i>myboard</i>, SWUpdate searches and finds myboard.stable.copy1(2). When running on different boards, SWUpdate does not find an entry corresponding to the boardname and it falls back to the version without boardname. This allows to realize the same release for different boards having a completely different hardware. <i>myboard</i> could have an eMMC and an ext4 filesystem, while another device can have raw flash and install an UBI filesystem. Nevertheless, they are both just a different format of the same release and they could be described together in sw-description. It is important to understand the priorities how SWUpdate scans for entries during the parsing.</p> <h3>Using links</h3>
<p>sw-description can become very complex. Let's think to have just one board, but in multiple hw revision and they differ in Hardware. Some of them can be grouped together, some of them require a dedicated section. A way (but not the only one !) could be to add <i>mode</i> and selects the section with <i>-e stable,&lt;rev number&gt;</i>.</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        myboard = {
            stable = {
                hardware-compatibility: [&quot;1.0&quot;, &quot;1.2&quot;, &quot;2.0&quot;, &quot;1.3&quot;, &quot;3.0&quot;, &quot;3.1&quot;];
                rev-1.0: {
                        images: (
                                ...
                        );
                        scripts: (
                                ...
                        );
                }
                rev-1.2: {
                        hardware-compatibility: [&quot;1.2&quot;];
                        images: (
                                ...
                        );
                        scripts: (
                                ...
                        );
                }
                rev-2.0: {
                        hardware-compatibility: [&quot;2.0&quot;];
                        images: (
                                ...
                        );
                        scripts: (
                           ...
                        );
                }
                rev-1.3: {
                        hardware-compatibility: [&quot;1.3&quot;];
                        images: (
                            ...
                        );
                        scripts: (
                            ...
                        );
                }
                rev-3.0:
                {
                        hardware-compatibility: [&quot;3.0&quot;];
                        images: (
                                ...
                        );
                        scripts: (
                                ...
                        );
                }
                rev-3.1:
                {
                        hardware-compatibility: [&quot;3.1&quot;];
                        images: (
                                ...
                        );
                        scripts: (
                                ...
                        );
                }
             }
        }
}
</pre>
<p>If each of them requires an own section, it is the way to do. Anyway, it is more probable than revisions can be grouped together, for example board with the same major revision number could have the same installation instructions. This leads in the example to 3 groups for rev1.X, rev2.X, and rev3.X. Links allow one to group section together. When a &quot;ref&quot; is found when SWUpdate searches for a group (images, files, script, bootenv), it replaces the current path in the tree with the value of the string. In this way, the example above can be written in this way:</p> 
<pre> software =
 {
         version = &quot;0.1.0&quot;;
         myboard = {
             stable = {
                 hardware-compatibility: [&quot;1.0&quot;, &quot;1.2&quot;, &quot;2.0&quot;, &quot;1.3&quot;, &quot;3.0&quot;, &quot;3.1&quot;];
                 rev-1x: {
                         images: (
                            ...
                         );
                         scripts: (
                             ...
                         );
                 }
                 rev1.0 = {
                         ref = &quot;#./rev-1x&quot;;
                 }
                 rev1.2 = {
                         ref = &quot;#./rev-1x&quot;;
                 }
                 rev1.3 = {
                         ref = &quot;#./rev-1x&quot;;
                 }
                 rev-2x: {
                         images: (
                              ...
                         );
                         scripts: (
                              ...
                         );
                 }
                 rev2.0 = {
                         ref = &quot;#./rev-2x&quot;;
                 }
                 rev-3x: {
                         images: (
                              ...
                         );
                         scripts: (
                               ...
                         );
                 }
                 rev3.0 = {
                         ref = &quot;#./rev-3x&quot;;
                 }
                 rev3.1 = {
                         ref = &quot;#./rev-3x&quot;;
                 }
              }
         }
}
</pre>
<p>The link can be absolute or relative. The keyword <i>&quot;ref&quot;</i> is used to indicate a link. If this is found, SWUpdate will traverse the tree and replaces the current path with the values find in the string pointed by &quot;ref&quot;. There are simple rules for a link:</p> <ul> <li>it must start with the character '#'</li> <li>&quot;.&quot; points to the current level in the tree, that means the parent of &quot;ref&quot;</li> <li>&quot;..&quot; points to the parent level in the tree</li> <li>&quot;/&quot; is used as filed separator in the link</li>
</ul>
<p>A relative path has a number of leading &quot;../&quot; to move the current cursor to the parent leaf of the tree. In the following example, rev40 sets a link to a &quot;common&quot; section, where <i>images</i> is found. This is sets via a link, too, to a section in the parent node. The path <i>software.myboard.stable.common.images</i> is then replaced by <i>software.myboard.stable.trythis</i></p> 
<pre>software =
{
  version = {
          ref = &quot;#./commonversion&quot;;
  }
  hardware-compatibility = [&quot;rev10&quot;, &quot;rev11&quot;, &quot;rev20&quot;];
  commonversion = &quot;0.7-linked&quot;;
pc:{
  stable:{
    common:{
        images =
        {
          ref = &quot;#./../trythis&quot;;
        }
      };
    trythis:(
        {
        filename = &quot;rootfs1.ext4&quot;;
        device = &quot;/dev/mmcblk0p8&quot;;
        type = &quot;raw&quot;;
        } ,
        {
        filename = &quot;rootfs5.ext4&quot;;
        device = &quot;/dev/mmcblk0p7&quot;;
        type = &quot;raw&quot;;
        }
      );
    pdm3rev10:
      {
      images:(
          {
          filename = &quot;rootfs.ext3&quot;; device = &quot;/dev/mmcblk0p2&quot;;}
        );
      uboot:(
          { name = &quot;bootpart&quot;;
          value = &quot;0:2&quot;;}
        );
      };
      pdm3rev11 =
      {
        ref = &quot;#./pdm3rev10&quot;;
      }
      pdm3rev20 =
      {
        ref = &quot;#./pdm3rev10&quot;;
      }
      pdm3rev40 =
      {
        ref = &quot;#./common&quot;;
      }
    };
  };
}
</pre>
<p>Each entry in sw-description can be redirect by a link as in the above example for the &quot;version&quot; attribute.</p> <h3>hardware-compatibility</h3>
<p><b>hardware-compatibility: [ &quot;major.minor&quot;, &quot;major.minor&quot;, ... ]</b></p>
<p>This entry lists the hardware revisions that are compatible with this software image.</p>
<p>Example:</p> 
<pre>hardware-compatibility: [ &quot;1.0&quot;, &quot;1.2&quot;, &quot;1.3&quot;];
</pre>
<p>This defines that the software is compatible with HW-Revisions 1.0, 1.2, and 1.3, but not with 1.1 or any other version not explicitly listed here. In the above example, compatibility is checked by means of string comparison. If the software is compatible with a large number of hardware revisions, it may get cumbersome to enumerate all compatible versions. To allow more compact specifications, regular expressions (POSIX extended) can be used by adding a prefix <b>#RE:</b> to the entry. Rewriting the above example would yield:</p> 
<pre>hardware-compatibility: [ &quot;#RE:^1\.[023]$&quot; ];
</pre>
<p>It is in the responsibility of the respective project to find the revision of the board on which SWUpdate is running. No assumptions are made about how the revision can be obtained (GPIOs, EEPROM,..) and each project is free to select the most appropriate way. In the end the result must be written to the file <b>/etc/hwrevision</b> (or in another file if specified as configuration option) before SWUpdate is started.</p> <h3>partitions : UBI layout</h3>
<p>This tag allows one to change the layout of UBI volumes. Please take care that MTDs are not touched and they are configured by the Device Tree or in another way directly in kernel.</p> 
<pre>partitions: (
        {
                name = &lt;volume name&gt;;
                size = &lt;size in bytes&gt;;
                device = &lt;MTD device&gt;;
        }
);
</pre>
<p>All fields are mandatory. SWUpdate searches for a volume of the given name and if necessary adjusts size or type (see below). If no volume with the given name is found, a new volume is created on the UBI device attached to the MTD device given by <b>device</b>. <b>device</b> can be specified by number (e.g. &quot;mtd4&quot;) or by name (the name of the MTD device, e.g. &quot;ubi_partition&quot;). The UBI device is attached automatically.</p>
<p>The default behavior of swupdate is to create a dynamic UBI volume. To create a static volume, add a line <b>data = &quot;static&quot;;</b> to the respective partition entry.</p>
<p>If a size of 0 is given, the volume will be deleted if it exists. This can be used to remove orphan volumes possibly created by older software versions which are not required anymore.</p> <h3>images</h3>
<p>The tag &quot;images&quot; collects the image that are installed to the system. The syntax is:</p> 
<pre>images: (
        {
                filename[mandatory] = &lt;Name in CPIO Archive&gt;;
                volume[optional] = &lt;destination volume&gt;;
                device[optional] = &lt;destination volume&gt;;
                mtdname[optional] = &lt;destination mtd name&gt;;
                type[optional] = &lt;handler&gt;;
                /* optionally, the image can be copied at a specific offset */
                offset[optional] = &lt;offset&gt;;
                /* optionally, the image can be compressed if it is in raw mode */
                compressed;
        },
        /* Next Image */
        .....
);
</pre>
<p><i>volume</i> is only used to install the image in a UBI volume. <i>volume</i> and <i>device</i> cannot be used at the same time. If device is set, the raw handler is automatically selected.</p>
<p>The following example is to update a UBI volume:</p> 
<pre>{
        filename = &quot;core-image-base.ubifs&quot;;
        volume = &quot;rootfs&quot;;
}
</pre>
<p>To update an image in raw mode, the syntax is:</p> 
<pre>{
        filename = &quot;core-image-base.ext3&quot;;
        device = &quot;/dev/mmcblk0p1&quot;;
}
</pre>
<p>To flash an image at a specific offset, the syntax is:</p> 
<pre>{
        filename = &quot;u-boot.bin&quot;;
        device = &quot;/dev/mmcblk0p1&quot;;
        offset = &quot;16K&quot;;
}
</pre>
<p>The offset handles the following multiplicative suffixes: K=1024 and M=1024*1024.</p>
<p>However, writing to flash in raw mode must be managed in a special way. Flashes must be erased before copying, and writing into NAND must take care of bad blocks and ECC errors. For these reasons, the handler &quot;flash&quot; must be selected:</p>
<p>For example, to copy the kernel into the MTD7 of a NAND flash:</p> 
<pre>{
        filename = &quot;uImage&quot;;
        device = &quot;mtd7&quot;;
        type = &quot;flash&quot;;
}
</pre>
<p>The <i>filename</i> is mandatory. It is the Name of the file extracted by the stream. <i>volume</i> is only mandatory in case of UBI volumes. It should be not used in other cases.</p>
<p>Alternatively, for the handler “flash”, the <i>mtdname</i> can be specified, instead of the device name:</p> 
<pre>{
        filename = &quot;uImage&quot;;
        mtdname = &quot;kernel&quot;;
        type = &quot;flash&quot;;
}
</pre>
<p>The flash handler supports optional properties for NAND devices:</p> <ul> <li><b>noecc = &quot;true&quot;</b>: write in raw mode without ECC (equivalent to <b>nandwrite --noecc</b>).</li> <li><b>oob = &quot;true&quot;</b>: the input image contains OOB data and SWUpdate writes it alongside page data (equivalent to <b>nandwrite --oob</b>). The input layout is <b>[page data][oob]</b> repeated for each page.</li>
</ul><p>Example:</p> 
<pre>{
        filename = &quot;raw-nand.bin&quot;;
        device = &quot;mtd7&quot;;
        type = &quot;flash&quot;;
        properties = {
                noecc = &quot;true&quot;;
                oob = &quot;true&quot;;
        };
}
</pre>
<h3>Files</h3>
<p>It is possible to copy single files instead of images. This is not the preferred way, but it can be used for debugging or special purposes.</p> 
<pre>files: (
        {
                filename = &lt;Name in CPIO Archive&gt;;
                path = &lt;path in filesystem&gt;;
                device[optional] = &lt;device node &gt;;
                filesystem[optional] = &lt;filesystem for mount&gt;;
                properties[optional] = {create-destination = &quot;true&quot;;}
        }
);
</pre>
<p>Entries in &quot;files&quot; section are managed as single files. The attributes &quot;filename&quot; and &quot;path&quot; are mandatory. Attributes &quot;device&quot; and &quot;filesystem&quot; are optional; they tell SWUpdate to mount device (of the given filesystem type, e.g. &quot;ext4&quot;) before copying &quot;filename&quot; to &quot;path&quot;. Without &quot;device&quot; and &quot;filesystem&quot;, the &quot;filename&quot; will be copied to &quot;path&quot; in the current rootfs.</p>
<p>As a general rule, swupdate doesn't copy out a file if the destination path doesn't exists. This behavior could be changed using the special property &quot;create-destination&quot;.</p>
<p>As another general rule, the raw file handler installs the file directly to the specified path. If the target file already exists and the raw file handler is interrupted, the existing file may be replaced by an empty or partially written file. A use case can exist where having an empty or corrupted file is worse than the existing file. For this reason, the raw file handler supports an &quot;atomic-install&quot; property. Setting the property to &quot;true&quot; installs the file to the specified path with &quot;.tmp&quot; appended to the filename. Once the contents of the file have been written and the buffer is flushed, the &quot;.tmp&quot; file is renamed to the target file. This minimizes chances that an empty or corrupted file is created by an interrupted raw file handler.</p> <h3>Scripts</h3>
<p>Scripts runs in the order they are put into the sw-description file. The result of a script is valuated by SWUpdate, that stops the update with an error if the result is 0.</p>
<p>They are copied into a temporary directory before execution and their name must be unique inside the same cpio archive.</p>
<p>If no type is given, SWUpdate default to &quot;lua&quot;. Please note that running a shell script opens a set of different security issues, check also chapter &quot;Best practice&quot;.</p> <h3>Lua</h3> 
<pre>scripts: (
        {
                filename = &lt;Name in CPIO Archive&gt;;
                type = &quot;lua&quot;;
        }
);
</pre>
<p>Lua scripts are run using the internal interpreter.</p>
<p>They must have at least one of the following functions:</p> 
<pre>function preinst()
</pre>
<p>SWUpdate scans for all scripts and check for a preinst function. It is called before installing the images.</p> 
<pre>function postinst()
</pre>
<p>SWUpdate scans for all scripts and check for a postinst function. It is called after installing the images.</p> 
<pre>function postfailure()
</pre>
<p>Only in case an update fails, SWUpdate scans for all scripts and check for a postfailure function. This could be useful in case it is necessary to restore a previous state, for example, in case the application was stop, it should run again.</p> <h3>shellscript</h3>
<p>SWUpdate will run the binary shell &quot;/bin/sh&quot; to execute the script.</p> 
<pre>scripts: (
        {
                filename = &lt;Name in CPIO Archive&gt;;
                type = &quot;shellscript&quot;;
        }
);
</pre>
<p>Shell scripts are called by forking the process and running the shell as /bin/sh. SWUpdate scans for all scripts and calls them before and after installing the images. SWUpdate passes 'preinst', 'postinst' or 'postfailure' as first argument to the script. If the data attribute is defined, its value is passed as the last argument(s) to the script.</p> <h3>preinstall</h3> 
<pre>scripts: (
        {
                filename = &lt;Name in CPIO Archive&gt;;
                type = &quot;preinstall&quot;;
        }
);
</pre>
<p>preinstall are shell scripts and called via system command. SWUpdate scans for all scripts and calls them before installing the images. If the data attribute is defined, its value is passed as the last argument(s) to the script.</p>
<p>Note that cannot be ensured that preinstall scripts run before an artifact is installed in streaming mode. In fact, if streaming is activated, the artifact must be installed as soon as it is received from network because there is no temporary copy. Because there is no fix order in the SWU, an artifact can be packed before any script in the SWU. The right way is to write an &quot;embedded-script&quot; in Lua inside sw-description: because it becomes part of sw-description, it runs when sw-description is parsed and before any handler runs, even before a partition handler.</p> <h3>postinstall</h3> 
<pre>scripts: (
        {
                filename = &lt;Name in CPIO Archive&gt;;
                type = &quot;postinstall&quot;;
        }
);
</pre>
<p>postinstall are shell scripts and called via system command. SWUpdate scans for all scripts and calls them after installing the images. If the data attribute is defined, its value is passed as the last argument(s) to the script.</p> <h3>Update Transaction and Status Marker</h3>
<p>By default, SWUpdate sets the bootloader environment variable &quot;recovery_status&quot; to &quot;in_progress&quot; prior to an update operation and either unsets it or sets it to &quot;failed&quot; after the update operation. This is an interface for SWUpdate-external tooling: If there is no &quot;recovery_status&quot; variable in the bootloader's environment, the update operation has been successful. Else, if there is a &quot;recovery_status&quot; variable with the value &quot;failed&quot;, the update operation has not been successful.</p>
<p>While this is in general essential behavior for firmware updates, it needn't be for less critical update operations. Hence, whether or not the update transaction marker is set by SWUpdate can be controlled by the boolean switch &quot;bootloader_transaction_marker&quot; which is global per <i>sw-description</i> file. It defaults to <b>true</b>. The following example snippet disables the update transaction marker:</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        bootloader_transaction_marker = false;
        ...
</pre>
<p>It is also possible to disable setting of the transaction marker entirely (and independently of the setting in <i>sw-description</i>) by starting SWUpdate with the <i>-M</i> option.</p>
<p>The same applies to setting the update state in the bootloader via its environment variable &quot;ustate&quot; (default) to <i>STATE_INSTALLED=1</i> or <i>STATE_FAILED=3</i> after an installation. This behavior can be turned off globally via the <i>-m</i> option to SWUpdate or per <i>sw-description</i> via the boolean switch &quot;bootloader_state_marker&quot;.</p> <h3>reboot flag</h3>
<p>It is possible to signal that a reboot for a specific update is not required. This information is evaluated by SWUpdate just to inform a backend about the transaction result. If a postinstall script (command line parameter -p) is passed at the startup to perform a reboot, it will be executed anyway because SWUpdate cannot know the nature of this script.</p>
<p>SWUpdate sends this information to the progress interface and it is duty of the listeners to interpret the information. The attribute is a boolean:</p> 
<pre>reboot = false;
</pre>
<p>Attribute belongs to the general section, where also version belongs. It is not required to activate the flag with <i>reboot = true</i> because it is the default behavior, so just disabling makes sense.</p>
<p>The tool <i>swupdate-progress</i> interprets the flag: if it was started with reboot support (-r parameter), it checks if a &quot;no-reboot&quot; message is received and disables to reboot the device for this specific update. When the transaction completes, the reboot feature is activated again in case a new update will require to reboot the device. This allows to have on the fly updates, where not the whole software is updated and a reboot is not required.</p> <h3>bootloader</h3>
<p>There are two ways to update the bootloader (currently U-Boot, GRUB, and EFI Boot Guard) environment. First way is to add a file with the list of variables to be changed and setting &quot;bootloader&quot; as type of the image. This informs SWUpdate to call the bootloader handler to manage the file (requires enabling bootloader handler in configuration). There is one bootloader handler for all supported bootloaders. The appropriate bootloader must be chosen from the bootloader selection menu in <i>menuconfig</i>.</p> 
<pre>images: (
        {
                filename = &quot;bootloader-env&quot;;
                type = &quot;bootloader&quot;;
        }
)
</pre>
<p>The format of the file is described in U-boot documentation. Each line is in the format</p> 
<pre>&lt;name of variable&gt;=&lt;value&gt;
</pre>
<p>if value is missing, the variable is unset.</p>
<p>The format is compatible with U-Boot &quot;env import&quot; command. It is possible to produce the file from target as result of &quot;env export&quot;.</p>
<p>Comments are allowed in the file to improve readability, see this example:</p> 
<pre># Default variables
bootslot=0
board_name=myboard
baudrate=115200
## Board Revision dependent
board_revision=1.0
</pre>
<p>The second way is to define in a group setting the variables that must be changed:</p> 
<pre>bootenv: (
        {
                name = &lt;Variable name&gt;;
                value = &lt;Variable value&gt;;
        }
)
</pre>
<p>SWUpdate will internally generate a script that will be passed to the bootloader handler for adjusting the environment.</p>
<p>For backward compatibility with previously built <i>.swu</i> images, the &quot;uboot&quot; group name is still supported as an alias. However, its usage is deprecated.</p> <h3>SWUpdate persistent variables</h3>
<p>Not all updates require to inform the bootloader about the update, and in many cases a reboot is not required. There are also cases where changing bootloader's environment is unwanted due to restriction for security. SWUpdate needs then some information after new software is running to understand if everything is fine or some actions like a fallback are needed. SWUpdate can store such as information in variables (like shell variables), that can be stored persistently. The library <i>libubootenv</i> provide a way for saving such kind as database in a power-cut safe mode. It uses the algorythm originally implemented in the U-Boot bootloader. It is then guaranteed that the system will always have a valid instance of the environment. The library supports multiple environment databases at the same time, identifies with <i>namespaces</i>. SWUpdate should be configured to set the namespace used for own variables. This is done by setting the attribute <i>namespace-vars</i> in the runtime configuration file (swupdate.cfg). See also example/configuration/swupdate.cfg for details.</p>
<p>The format is the same used with bootloader for single variable:</p> 
<pre>vars: (
        {
                name = &lt;Variable name&gt;;
                value = &lt;Variable value&gt;;
        }
)
</pre>
<p>SWUpdate will set these variables all at once like the bootloader variables. These environment is stored just before writing the bootloader environment, that is always the last step in an update.</p> <h3>Board specific settings</h3>
<p>Each setting can be placed under a custom tag matching the board name. This mechanism can be used to override particular setting in board specific fashion.</p>
<p>Assuming that the hardware information file <i>/etc/hwrevision</i> contains the following entry:</p> 
<pre>my-board 0.1.0
</pre>
<p>and the following description:</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        my-board = {
                bootenv: (
                {
                        name = &quot;bootpart&quot;;
                        value = &quot;0:2&quot;;
                }
                );
        };
        bootenv: (
        {
                name = &quot;bootpart&quot;;
                value = &quot;0:1&quot;;
        }
        );
}
</pre>
<p>SWUpdate will set <i>bootpart</i> to <i>0:2</i> in bootloader's environment for this board. For all other boards, <i>bootpart</i> will be set to <i>0:1</i>. Board specific settings take precedence over default scoped settings.</p> <h3>Software collections and operation modes</h3>
<p>Software collections and operations modes extend the description file syntax to provide an overlay grouping all previous configuration tags. The mechanism is similar to Board specific settings and can be used for implementing a dual copy strategy or delivering both stable and unstable images within a single update file.</p>
<p>The mechanism uses a custom user-defined tags placed within <i>software</i> scope. The tag names must not be any of: <i>version</i>, <i>hardware-compatibility</i>, <i>uboot</i>, <i>bootenv</i>, <i>files</i>, <i>scripts</i>, <i>partitions</i>, <i>images</i></p>
<p>An example description file:</p> 
<pre>software =
{
        version = &quot;0.1&quot;;
        hardware-compatibility = [ &quot;revA&quot; ];
        /* differentiate running image modes/sets */
        stable:
        {
                main:
                {
                        images: (
                        {
                                filename = &quot;rootfs.ext3&quot;;
                                device = &quot;/dev/mmcblk0p2&quot;;
                        }
                        );
                        bootenv: (
                        {
                                name = &quot;bootpart&quot;;
                                value = &quot;0:2&quot;;
                        }
                        );
                };
                alt:
                {
                        images: (
                        {
                                filename = &quot;rootfs.ext3&quot;;
                                device = &quot;/dev/mmcblk0p1&quot;;
                        }
                        );
                        bootenv: (
                        {
                                name = &quot;bootpart&quot;;
                                value = &quot;0:1&quot;;
                        }
                        );
                };
        };
}
</pre>
<p>The configuration describes a single software collection named <i>stable</i>. Two distinct image locations are specified for this collection: <i>/dev/mmcblk0p1</i> and <i>/dev/mmcblk0p2</i> for <i>main</i> mode and <i>alt</i> mode respectively.</p>
<p>This feature can be used to implement a dual copy strategy by specifying the collection and mode explicitly.</p> <h3>Versioning schemas in SWUpdate</h3>
<p>SWUpdate can perform version comparisons for the whole Software by checking the <i>version</i> attribute in the common part of sw-description and / or for single artifacts. SWUpdate supports two different version schemas, and they must be followed if version comparison is requested.</p> <h3>Numbering schema (default)</h3>
<p>SWUpdate supports a version based on the schema:</p> 
<pre>&lt;major&gt;.&lt;minor&gt;.&lt;revision&gt;.&lt;build&gt;
</pre>
<p>where each field is a plain number (no alphanumeric) in the range 0..65535. User can add further fields using the dot separator, but they are not considered for version comparison. SWUpdate will check if a version number is set according to this rule and fall back to semantic version upon failure. The version is converted to a 64 bit number (each field is 16 bit) and compared against the running version of the same artifact.</p>
<p>Please consider that, because additional fields are descriptive only, for the comparison they are not considered. This example contains version numbers that are interpreted as the same version number by SWUpdate:</p> 
<pre>1.2.3.4
1.2.3.4.5
1.2.3.4.5.6
</pre>
<p>But the following is different:</p> 
<pre>1.2.3.4-alpha
</pre>
<p>And it is treated as semantic version.</p> <h3>Semantic version</h3>
<p>SWUpdate supports semantic &lt;https://semver.org/&gt; version. See official documentation for more details.</p> <h3>Checking version of installed software</h3>
<p>SWUpdate can optionally verify if a sub-image is already installed and, if the version to be installed is exactly the same, it can skip to install it. This is very useful in case some high risky image should be installed or to speed up the upgrade process. One case is if the bootloader needs to be updated. In most time, there is no need to upgrade the bootloader, but practice showed that there are some cases where an upgrade is strictly required - the project manager should take the risk. However, it is nicer to have always the bootloader image as part of the .swu file, allowing to get the whole distro for the device in a single file, but the device should install it just when needed.</p>
<p>SWUpdate searches for a file (/etc/sw-versions is the default location) containing all versions of the installed images. This must be generated before running SWUpdate. The file must contain pairs with the name of image and version, as:</p> 
<pre>&lt;name of component&gt;     &lt;version&gt;
</pre>
<p>In sw-description, the optional attributes &quot;name&quot;, &quot;version&quot;, and &quot;install-if-different&quot; provide the connection. Name and version are then compared with the data in the versions file. install-if-different is a boolean that enables the check for this image. It is then possible to check the version just for a subset of the images to be installed.</p>
<p>If used with &quot;install-if-different&quot;, then version can be any string. For example:</p> 
<pre>bootloader              2015.01-rc3-00456-gd4978d
kernel                  3.17.0-00215-g2e876af
</pre>
<p>There is also an attribute &quot;install-if-higher&quot; that checks if the version of the new software is higher than the version of the installed software. If it's false, the new software isn't installed. The goal is to avoid installing an older version of software.</p>
<p>In this case, version can be any of 2 formats. Either the version consists of <i>up to</i> 4 numbers in the range 0..65535 separated by a dot, e.g. <i>&lt;major&gt;.&lt;minor&gt;.&lt;rev&gt;.&lt;build&gt;</i>, or it is a semantic version &lt;https://semver.org&gt;.</p> 
<pre>bootloader              2018.03.01
kernel                  3.17.0-pre1+g2e876af
rfs                     0.17-foo3.bar5+2020.07.01
app                     1.7
</pre>
<p>It is advised not to mix version formats! Semantic versions only support 3 numbers (major, minor, patch) and the fourth number will be silently dropped if present.</p> <h3>Update Types</h3>
<p>There are use cases where distinct updates are preferred, for example an OS update or an Application update. SWUpdate is unaware of this, and rules are defined globally into the configuration file (swupdate.cfg) or in the description file as part of SWU. However, it could be required to overwrite some global rules, and specific updates require different setups. For example, an application update could require a different pre- or post- update script, and the accepted versions generally differ from the ones for OS. For this reason &quot;update-types&quot; are introduced. They must be listed in swupdate.cfg (see example for this file), and sw-description will identify which is the type of the SWU. For example:</p> 
<pre>update-type = &quot;application&quot;;
</pre>
<p>To make it valid, swupdate.cfg must have an entry to identify it, else the update will fail because the specific typoe was not found. In swupdate.cfg there will be something like:</p> 
<pre>update-types: (
 {
         name = &quot;OS&quot;;
         postupdatecmd = &quot;/usr/bin/echo Finished !&quot;;
         no-downgrading = &quot;5.0&quot;;
         preupdatecmd = &quot;/usr/bin/echo Hello&quot;;
         max-version = &quot;8.99&quot;;
         no-reinstalling = &quot;5.5&quot;;
         reboot = &quot;enabled&quot;;
 },
 {
         name = &quot;Application&quot;;
         postupdatecmd = &quot;/usr/bin/echo Finished !&quot;;
         no-downgrading = &quot;3.0&quot;;
         preupdatecmd = &quot;/usr/bin/echo Hello&quot;;
         max-version = &quot;5.99&quot;;
         no-reinstalling = &quot;4.5&quot;;
         reboot = &quot;disabled&quot;;
 }
)
</pre>
<p>Further releases could add new parameters that are specific for an update. If a type is specified, SWUpdate will overwrite the rules set in the &quot;global&quot; section of swupdate.cfg with the specific one. Values in the &quot;globals&quot; are still identified with a type, that SWUpdate calls &quot;default&quot;.</p>
<p>A flag into swupdate.cfg (update-type-required, globals section) will force that &quot;update-type&quot; is mandatory, and SWU without the type set will be simply rejected.</p>
<p>The flag reboot identifies if the update will be followed by a reboot or it is marked as &quot;no rebootable&quot;. This can still be overwritten by the global attribute &quot;reboot&quot; in sw-description.</p> <h3>Embedded Script</h3>
<p>It is possible to embed a script inside sw-description. This is useful in a lot of conditions where some parameters are known just by the target at runtime. The script is global to all sections, but it can contain several functions that can be specific for each entry in the sw-description file.</p>
<p>These attributes are used for an embedded-script:</p> 
<pre>embedded-script = &quot;&lt;Lua code&gt;&quot;
</pre>
<p>It must be taken into account that the parser has already run and usage of double quotes can interfere with the parser. For this reason, each double quote in the script must be escaped.</p>
<p>That means a simple Lua code as:</p> 
<pre>print (&quot;Test&quot;)
</pre>
<p>must be changed to:</p> 
<pre>print (\&quot;Test\&quot;)
</pre>
<p>If not, the parser thinks to have the closure of the script and this generates an error. See the examples directory for examples how to use it. Any entry in files or images can trigger one function in the script. The &quot;hook&quot; attribute tells the parser to load the script and to search for the function pointed to by the hook attribute. For example:</p> 
<pre>files: (
        {
                filename = &quot;examples.tar&quot;;
                type = &quot;archive&quot;;
                path = &quot;/tmp/test&quot;;
                hook = &quot;set_version&quot;;
                preserve-attributes = true;
        }
);
</pre>
<p>After the entry is parsed, the parser runs the Lua function pointed to by hook. If Lua is not activated, the parser raises an error because a sw-description with an embedded script must be parsed, but the interpreter is not available.</p>
<p>Each Lua function receives as parameter a table with the setup for the current entry. A hook in Lua is in the format:</p> 
<pre>function lua_hook(image)
</pre>
<p>image is a table where the keys are the list of available attributes. If an attribute contains a &quot;-&quot;, it is replaced with &quot;_&quot;, because &quot;-&quot; cannot be used in Lua. This means, for example, that:</p> 
<pre>install-if-different ==&gt; install_if_different
installed-directly   ==&gt; installed_directly
</pre>
<p>Attributes can be changed in the Lua script and values are taken over on return. The Lua function must return 2 values:</p> <ul> <li>a boolean, to indicate whether the parsing was correct</li> <li>the image table or nil to indicate that the image should be skipped</li>
</ul>
<p>Example:</p> 
<pre>function set_version(image)
        print (\&quot;RECOVERY_STATUS.RUN: \&quot;.. swupdate.RECOVERY_STATUS.RUN)
        for k,l in pairs(image) do
                swupdate.trace(\&quot;image[\&quot; .. tostring(k) .. \&quot;] = \&quot; .. tostring(l))
        end
        image.version = \&quot;1.0\&quot;
        image.install_if_different = true
        return true, image
end
</pre>
<p>The example sets a version for the installed image. Generally, this is detected at runtime reading from the target.</p> <h3>Attribute reference</h3>
<p>There are 4 main sections inside sw-description:</p> <ul> <li>images: entries are images and SWUpdate has no knowledge about them.</li> <li>files: entries are files, and SWUpdate needs a filesystem for them. This is generally used to expand from a tar-ball or to update single files.</li> <li>scripts: all entries are treated as executables, and they will be run twice (as pre- and post- install scripts).</li> <li>bootenv: entries are pair with bootloader environment variable name and its value.</li>
</ul><h3>Attributes in sw-description</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td style="border-right-style: solid;">Applies to</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">filename</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>filename as found in the cpio archive</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">volume</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images</td> <td>Just if type = &quot;ubivol&quot;. UBI volume where image must be installed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ubipartition</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images</td> <td>Just if type = &quot;ubivol&quot;. Volume to be created or adjusted with a new size</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">device</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files</td> <td>devicenode as found in /dev or a symlink to it. Can be specified as absolute path or a name in /dev folder For example if /dev/mtd-dtb is a link to /dev/mtd3 &quot;mtd3&quot;, &quot;mtd-dtb&quot;, &quot;/dev/mtd3&quot; and &quot;/dev/mtd-dtb&quot; are valid names. Usage depends on handler. For files, it indicates on which device the &quot;filesystem&quot; must be mounted. If not specified, the current rootfs will be used.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">filesystem</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">files</td> <td>indicates the filesystem type where the file must be installed. Only used if &quot;device&quot; attribute is set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">path</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">files</td> <td>For files: indicates the path (absolute) where the file must be installed. If &quot;device&quot; and &quot;filesystem&quot; are set, SWUpdate will install the file after mounting &quot;device&quot; with &quot;filesystem&quot; type. (path is always relative to the mount point.)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">preserve-attributes</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">files</td> <td>flag to control whether the following attributes will be preserved when files are unpacked from an archive (assuming destination filesystem supports them, of course): timestamp, uid/gid (numeric), perms, file attributes, extended attributes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">type</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>string identifier for the handler, as it is set by the handler when it registers itself. Example: &quot;ubivol&quot;, &quot;raw&quot;, &quot;rawfile&quot;,</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">compressed</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files</td> <td>string to indicate the &quot;filename&quot; is compressed and must be decompressed before being installed. the value denotes the compression type. currently supported values are &quot;xz&quot;, &quot;zlib&quot;, &quot;zstd&quot; and &quot;lz4&quot;.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">compressed</td> <td style="border-right-style: solid;">bool (dep recated)</td> <td style="border-right-style: solid;">images files</td> <td>Deprecated. Use the string form. true is equal to 'compressed = &quot;zlib&quot;'.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">installed-directly</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">images</td> <td>flag to indicate that image is streamed into the target without any temporary copy. Not all handlers support streaming.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">bootenv</td> <td>name of the bootloader variable to be set.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">value</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">bootenv</td> <td>value to be assigned to the bootloader variable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files</td> <td>name that identifies the sw-component it can be any string and it is compared with the entries in sw-versions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">version</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files</td> <td>version for the sw-component it can be any string and it is compared with the entries in sw-versions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">description</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;"></td> <td>user-friendly description of the swupdate archive (any string)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">reboot</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;"></td> <td>allows to disable reboot for the current running update</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">install-if-different</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">images files</td> <td>flag if set, name and version are compared with the entries in sw-versions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">install-if-higher</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">images files</td> <td>flag if set, name and version are compared with the entries in sw-versions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">install-if-hash-different</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">images (raw only)</td> <td>flag if set, the hash of the image on the board is compared with the hash in sw-description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">encrypted</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>string to indicate the artefact is encrypted with this cipher. e.g 'encrypted = &quot;aes-cbc&quot;'. See swupdate_aes.h for supported values.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">encrypted</td> <td style="border-right-style: solid;">bool</td> <td style="border-right-style: solid;">images files scripts</td> <td>Use the string form, if the key is provided within the sw-description. true is equal to 'encrypted = &quot;aes-cbc&quot;'.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">aes-key</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>AES key for encrypted artifacts Note: This key should only be used if sw-description is encrypted (symmetrically or asymmetrically). It must be provided as an ASCII hex string of 16, 24, or 32 characters.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ivt</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>Optional IVT for encrypted artefacts. It has no effect if &quot;encrypted&quot; is not set. Each artefact can have an own IVT to avoid attacker can guess the the key. It is an ASCII string of 32 chars</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">data</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>This is used to pass arbitrary data to a handler.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sha256</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files scripts</td> <td>sha256 hash of image, file or script. Used for verification of signed images.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">embedded-script</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;"></td> <td>Lua code that is embedded in the sw-description file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images</td> <td>Optional destination offset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">hook</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images files</td> <td>The name of the function (Lua) to be called when the entry is parsed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mtdname</td> <td style="border-right-style: solid;">string</td> <td style="border-right-style: solid;">images</td> <td>name of the MTD to update. Used only by the flash handler to identify the the mtd to update, instead of specifying the devicenode</td> </tr> <tr> <td style="border-right-style: solid;">size</td> <td style="border-right-style: solid;">int64</td> <td style="border-right-style: solid;">images files scripts</td> <td>size of the file as it is expected in the SWU. If set and the cpio size does not match for some reason the update will fail with an error.</td> </tr>
</table> <h2>UPDATE IMAGES FROM VERIFIED SOURCE</h2>
<p>It is becoming very important that a device must not only be safely updated, but also that it can verify if the delivered image is coming from a known source and it was not corrupted introducing some malware.</p>
<p>To achieve this goal, SWUpdate must verify the incoming images. There are several ways to do this. Should the compound image be signed ? Or some parts of it ?</p>
<p>Advantages and disadvantages are described in the following chapter.</p> <h3>Signing the compound image</h3>
<p>It looks quite straightforward if the whole compound image is signed. However, this has some heavy drawbacks. It is not possible to know if the image is verified until the whole image is loaded. This means that verification can be done after installing the single images instead of doing it before touching the device. This leads to have some uninstall procedure if part of a not verified image is already installed, procedures that cannot be safe in case of power off letting some unwanted piece of software on the device.</p> <h3>Signing the sub-images</h3>
<p>If each sub-image is signed, the verification is done before calling the corresponding hardware. Only signed images can be installed. Anyway, this remains unbound with the description of the release in sw-description. Even if sw-description is signed, an attacker can mix signed images together generating a new compound image that can be installed as well, because all sub-images are verified.</p> <h3>Combining signing sw-description with hash verification</h3>
<p>To avoid the described drawbacks, SWUpdate combines signed sw-description with the verification of hashes for each single image. This means that only sw-description generated by a verified source can be accepted by the installer. sw-description contains hashes for each sub-image to verify that each delivered sub-image really belongs to the release.</p> <h3>Choice of algorithm</h3>
<p>The algorithm chosen to sign and verify the sw-description file can be selected via menuconfig. Currently, the following mechanisms are implemented:</p> <ul> <li>RSA Public / private key. The private key belongs to the build system, while the public key must be installed on the target.</li> <li>CMS using certificates</li> <li>GPG key signing</li>
</ul><p>For RSA and CMS algorithms, key or certificate is passed to SWUpdate with the <i>-k</i> parameter.</p> <h3>Architecture of crypto subsystem</h3>
<p>The subsystem consists of crypto &quot;providers&quot;, services and modules. A provider is a library that allows to build services. It is an external library like openSSL. Modules will use one of the provider to implement one service. SWUpdate defines three type of services : Verification, Hashing and Decryption.</p>
<p>The modules are the specific implementation of one of the services with an algorithm supported by the provided. It can be CMS, AES, pkcs#11, etc. Multiple modules can be installed, and the choice can be done at runtime. [image]</p> <h3>Tool to generate keys / certificates</h3>
<p>For RSA and CMS signing, the <i>openssl</i> tool is used to generate the keys. This is part of the OpenSSL project. A complete documentation can be found at the openSSL Website &lt;https://www.openssl.org/docs/manmaster/man1/openssl.html&gt;.</p>
<p>For GPG, <i>gpg</i> can be used to generate the keys and to sign the images. A complete documentation can be found at the GnuPG Website &lt;https://www.gnupg.org&gt;.</p> <h3>Usage with RSA PKCS#1.5 or RSA PSS</h3> <h3>Generating private and public key</h3>
<p>First, the private key must be created:</p> 
<pre>openssl genrsa -aes256 -out priv.pem
</pre>
<p>This asks for a passphrase. It is possible to retrieve the passphrase from a file - of course, this must be protected against intrusion.</p> 
<pre>openssl genrsa -aes256 -passout file:passout -out priv.pem
</pre>
<p>The private key is used to export the public key with:</p> 
<pre>openssl rsa -in priv.pem -out public.pem -outform PEM -pubout
</pre>
<p>&quot;public.pem&quot; contains the key in a format suitable for swupdate. The file can be passed to swupdate at the command line with the -k parameter.</p> <h3>How to sign with RSA</h3>
<p>Signing the image with rsa-pkcs#1.5 is very simple:</p> 
<pre>openssl dgst -sha256 -sign priv.pem sw-description &gt; sw-description.sig
</pre>
<p>Signing the image with rsa-pss is also very simple:</p> 
<pre>openssl dgst -sha256 -sign priv.pem -sigopt rsa_padding_mode:pss \
    -sigopt rsa_pss_saltlen:-2 sw-description &gt; sw-description.sig
</pre>
<h3>Usage with certificates and CMS</h3> <h3>Generating self-signed certificates</h3> 
<pre>openssl req -x509 -newkey rsa:4096 -noenc -keyout mycert.key.pem \
    -out mycert.cert.pem -subj &quot;/O=SWUpdate/CN=target&quot; \
    -addext extendedKeyUsage=1.3.6.1.5.5.7.3.4 -addext keyUsage=digitalSignature
</pre>
<p>Check the documentation for more information about parameters. The &quot;mycert.key.pem&quot; contains the private key and it is used for signing. It is <i>not</i> delivered on the target.</p>
<p>The target must have &quot;mycert.cert.pem&quot; installed - this is used by SWUpdate for verification.</p>
<p><b>Note:</b></p> <p>The extendedKeyUsage value of &quot;1.3.6.1.5.5.7.3.4&quot; refers to &quot;emailProtection&quot;. For &quot;codeSigning&quot; use &quot;1.3.6.1.5.5.7.3.3&quot;.</p><h3>Using PKI issued certificates</h3>
<p>It is also possible to use PKI issued code signing certificates. However, SWUpdate uses OpenSSL library for handling CMS signatures and by default the library requires the following attributes to be set on the signing certificate:</p> 
<pre>keyUsage=digitalSignature
extendedKeyUsage=emailProtection
</pre>
<p>It is possible to change the default extendedKeyUsage value by setting the cert-purpose parameter in swupdate.cfg.</p>
<p>It is also possible to completely disable signing certificate key usage checking if this requirement cannot be satisfied. This is controlled by <i>CONFIG_CMS_IGNORE_CERTIFICATE_PURPOSE</i> configuration option.</p> <h3>How to sign with CMS</h3>
<p>Signing the image is simple as in the previous case:</p> 
<pre>openssl cms -sign -in  sw-description -out sw-description.sig -signer mycert.cert.pem \
        -inkey mycert.key.pem -outform DER -nosmimecap -binary
</pre>
<h3>Usage with GNU PG</h3> <h3>Generating a new keypair</h3>
<p>First, a primary keypair needs to be generated</p> 
<pre>gpg --gen-key
</pre>
<p>The generated keys can be listed as follows</p> 
<pre>gpg -k
</pre>
<p>Check the documentation for more information about parameters.</p> <h3>How to sign with gpg</h3>
<p>Signing the image is very simple:</p> 
<pre>gpg --batch --output sw-description.sig
        --detach-sig sw-description
</pre>
<p>For an alternative GnuPG home directory, and if there are multiple keypairs, the following can be used to specify. In this example, the GnuPG home directory is in GPG_HOMEDIR, while the signing key is found in GPG_KEY.</p> 
<pre>gpg --batch --homedir &quot;${GPG_HOMEDIR}&quot; --default-key &quot;${GPG_KEY}&quot; --output sw-description.sig
        --detach-sig sw-description
</pre>
<h3>Building a signed SWU image</h3>
<p>There are two files, sw-description and its signature sw-description.sig. The signature file must always directly follow the description file.</p>
<p>Each image inside sw-description must have the attribute &quot;sha256&quot;, with the SHA256 sum of the image. If an image does not have the sha256 attribute, the whole compound image results as not verified and SWUpdate stops with an error before starting to install.</p>
<p>A simple script to create a signed image can be:</p> 
<pre>#!/bin/bash
MODE=&quot;RSA-PKCS-1.5&quot;
PRODUCT_NAME=&quot;myproduct&quot;
CONTAINER_VER=&quot;1.0&quot;
IMAGES=&quot;rootfs kernel&quot;
FILES=&quot;sw-description sw-description.sig $IMAGES&quot;
#if you use RSA
if [ x&quot;$MODE&quot; == &quot;xRSA-PKCS-1.5&quot; ]; then
    openssl dgst -sha256 -sign priv.pem sw-description &gt; sw-description.sig
elif if [ x&quot;$MODE&quot; == &quot;xRSA-PSS&quot; ]; then
    openssl dgst -sha256 -sign priv.pem -sigopt rsa_padding_mode:pss \
        -sigopt rsa_pss_saltlen:-2 sw-description &gt; sw-description.sig
elif if [ x&quot;$MODE&quot; == &quot;xGPG&quot; ]; then
    gpg --batch --homedir &quot;${GPG_HOME_DIR}&quot; --default-key &quot;${GPG_KEY}&quot; \
        --output sw-description.sig --detach-sig sw-description
else
    openssl cms -sign -in  sw-description -out sw-description.sig -signer mycert.cert.pem \
        -inkey mycert.key.pem -outform DER -nosmimecap -binary
fi
for i in $FILES;do
        echo $i;done | cpio -ov -H crc &gt;  ${PRODUCT_NAME}_${CONTAINER_VER}.swu
</pre>
<h3>Example for sw-description with signed image</h3>
<p>The example applies to a Beaglebone, installing Yocto images:</p> 
<pre>software =
{
        version = &quot;0.1.0&quot;;
        hardware-compatibility: [ &quot;revC&quot;];
        images: (
                {
                    filename = &quot;core-image-full-cmdline-beaglebone.ext3&quot;;
                    device = &quot;/dev/mmcblk0p2&quot;;
                    type = &quot;raw&quot;;
                    sha256 = &quot;43cdedde429d1ee379a7d91e3e7c4b0b9ff952543a91a55bb2221e5c72cb342b&quot;;
                }
        );
        scripts: (
                {
                    filename = &quot;test.lua&quot;;
                    type = &quot;lua&quot;;
                    sha256 = &quot;f53e0b271af4c2896f56a6adffa79a1ffa3e373c9ac96e00c4cfc577b9bea5f1&quot;;
                 }
        );
}
</pre>
<h3>Running SWUpdate with signed images</h3>
<p>Verification is activated by setting CONFIG_SIGNED_IMAGES in SWUpdate's configuration. If activated, SWUpdate will always check the compound image. For security reasons, it is not possible to disable the check at runtime.</p>
<p>For RSA and CMS signing, the -k parameter (public key file) is mandatory and the program stops if the public key is not passed. For CMS signing, CONFIG_SIGALG_CMS needs to be enabled.</p>
<p>When using CMS with OpenSSL, revocation checking can be enabled by passing <b>--crl-path</b> to SWUpdate. The file may contain one or more CRLs in PEM format, or a single CRL in DER format. If the signer certificate is revoked, verification fails.</p> 
<pre>swupdate -i image.swu -k /etc/swupdate/ca-chain.pem \
         --crl-path /etc/swupdate/revocations.pem
</pre>
<p>For a DER-encoded CRL, pass the binary file directly:</p> 
<pre>swupdate -i image.swu -k /etc/swupdate/ca-chain.pem \
         --crl-path /etc/swupdate/revocations.der
</pre>
<p>Revocation is only checked against the signer certificate. Revoking an intermediate CA in the trust chain requires enabling full-chain checking with <b>X509_V_FLAG_CRL_CHECK_ALL</b>.</p>
<p>By default, SWUpdate sets only <b>X509_V_FLAG_CRL_CHECK</b>. To enable full-chain checks, pass <b>--crl-check-all</b> (or set <b>crl-check-all = true</b> in the <b>globals</b> section of <b>swupdate.cfg</b>).</p> 
<pre>swupdate -i image.swu -k /etc/swupdate/ca-chain.pem \
         --crl-path /etc/swupdate/revocations.pem \
         --crl-check-all
</pre>
<p>For GPG signing, CONFIG_SIGALG_GPG needs to be enabled. The GPG key will need to be imported to the device's GnuPG home directory. To do this, the key will need to be exported:</p> 
<pre>gpg --export &lt;keyid&gt; --output &lt;public key&gt;
</pre>
<p>You can then copy it onto the device and import it into your public keyring:</p> 
<pre>gpg --import &lt;public key&gt;
</pre>
<p>To verify that the key has been imported successfully:</p> 
<pre>gpg --list-keys
</pre>
<p>SWUpdate will need need to be configured with the following parameters:</p> 
<pre>GnuPG Home directory: gpg-home-dir in swupdate.cfg
GPGME Protocol: gpgme-protocol in swupdate.cfg: openpgp or cms
</pre>
<h2>SYMMETRICALLY ENCRYPTED UPDATE IMAGES</h2>
<p>SWUpdate allows one to symmetrically encrypt update images using the AES block cipher in CBC mode. The following shows encryption with 256 bit key length but you may use other key lengths as well.</p> <h3>Building an Encrypted SWU Image</h3>
<p>First, create a key; for aes-256-cbc we need 32 bytes of key and 16 bytes for an initialisation vector (IV). A complete documentation can be found at the OpenSSL Website &lt;https://www.openssl.org/docs/manmaster/man1/openssl.html&gt;.</p> 
<pre>openssl rand -hex 32
# key, for example 390ad54490a4a5f53722291023c19e08ffb5c4677a59e958c96ffa6e641df040
openssl rand -hex 16
# IV, for example d5d601bacfe13100b149177318ebc7a4
</pre>
<p>Then, encrypt an image using this information via</p> 
<pre>openssl enc -aes-256-cbc -in &lt;INFILE&gt; -out &lt;OUTFILE&gt; -K &lt;KEY&gt; -iv &lt;IV&gt;
</pre>
<p>where <b>&lt;INFILE&gt;</b> is the unencrypted source image file and <b>&lt;OUTFILE&gt;</b> is the encrypted output image file to be referenced in <b>sw-description</b>. <b>&lt;KEY&gt;</b> is the hex value part of the 2nd line of output from the key generation command above and <b>&lt;IV&gt;</b> is the hex value part of the 3rd line.</p>
<p>Then, create a key file to be supplied to SWUpdate via the <i>-K</i> switch by putting the key and initialization vector hex values on one line separated by whitespace, e.g., for above example values</p> 
<pre>390ad54490a4a5f53722291023c19e08ffb5c4677a59e958c96ffa6e641df040 d5d601bacfe13100b149177318ebc7a4
</pre>
<p>Previous versions of SWUpdate allowed for a salt as third word in key file, that was never actually used for aes and has been removed.</p>
<p>You should change the IV with every encryption, see CWE-329 &lt;http://cwe.mitre.org/data/definitions/329.html&gt;. The <b>ivt</b> sw-description attribute overrides the key file's IV for one specific image.</p> <h3>Encryption of UBI volumes</h3>
<p>Due to a limit in the Linux kernel API for UBI volumes, the size reserved to be written on disk should be declared before actually writing anything.</p>
<p>See the property &quot;decrypted-size&quot; in UBI Volume Handler's documentation.</p> <h3>Example sw-description with Encrypted Image</h3>
<p>The following example is a (minimal) <b>sw-description</b> for installing a Yocto image onto a Beaglebone. Pay attention to the <b>encrypted = true;</b> setting.</p> 
<pre>software =
{
        version = &quot;0.0.1&quot;;
        images: ( {
                        filename = &quot;core-image-full-cmdline-beaglebone.ext3.enc&quot;;
                        device = &quot;/dev/mmcblk0p3&quot;;
                        encrypted = true;
                        ivt = &quot;65D793B87B6724BB27954C7664F15FF3&quot;;
                }
        );
}
</pre>
<h3>Running SWUpdate with Encrypted Images</h3>
<p>Symmetric encryption support is activated by setting the <b>ENCRYPTED_IMAGES</b> option in SWUpdate's configuration. Use the <i>-K</i> parameter to provide the symmetric key file generated above to SWUpdate.</p> <h3>Decrypting with a PKCS#11 token</h3>
<p>PKCS#11 support is activated by setting the <b>PKCS11</b> option in SWUpdate's configuration. The key file has to have a PKCS#11 URL instead of the key then, containing at least the elements of this example:</p> 
<pre>pkcs11:slot-id=42;id=%CA%FE%BA%BE?pin-value=1234&amp;module-path=/usr/lib/libsofthsm2.so 65D793B87B6724BB27954C7664F15FF3
</pre>
<p>The encryption key can be imported to the PKCS#11 token by using <b>pkcs11-tool</b> as follow:</p> 
<pre>echo -n &quot;390ad54490a4a5f53722291023c19e08ffb5c4677a59e958c96ffa6e641df040&quot; |  xxd -p -r &gt; swupdate-aes-key.bin
pkcs11-tool --module /usr/lib/libsofthsm2.so --slot 0x42 --login --write-object swupdate-aes-key.bin  --id CAFEBABE --label swupdate-aes-key  --type secrkey --key-type AES:32
</pre>
<h3>Backing the PKCS#11 Token with a TPM2 (tpm2-pkcs11)</h3>
<p>The tpm2-pkcs11 &lt;https://github.com/tpm2-software/tpm2-pkcs11&gt; project provides a PKCS#11 library that stores all key material inside the TPM2 chip. This means the AES image-decryption key never appears in plaintext outside the TPM at runtime.</p> <h3>Prerequisites</h3>
<p>The TPM 2 chip must support AES, which is optional.</p>
<p>Install the runtime library and the management tool (package names vary by distribution):</p> 
<pre>apt-get install libtpm2-pkcs11-tools libtpm2-pkcs11-1
</pre>
<h3>Setting up the TPM2-backed Token</h3>
<p>The recommended workflow is:</p> <dl> 
<dt>1.</dt> 
<dd>Generate the AES key on a trusted offline build host.</dd> 
<dt>2.</dt> 
<dd>Use it to encrypt the update images with OpenSSL (see above).</dd> 
<dt>3.</dt> 
<dd>Determine the slot-id of the TPM-backed token.</dd> 
<dt>4.</dt> 
<dd>Import the key into the TPM-backed token on the target device.</dd> 
<dt>5.</dt> 
<dd>Delete the plaintext key file from the target.</dd>
</dl><p><b>Step 1: Initialize the persistent store</b></p>
<p>Run once; creates a primary key inside the TPM:</p> 
<pre>tpm2_ptool init
</pre>
<p>By default the store is created in <b>~/.tpm2_pkcs11</b>. For a system-wide deployment set the environment variable <b>TPM2_PKCS11_STORE</b> to a suitable path before running all <b>tpm2_ptool</b> commands, for example:</p> 
<pre>export TPM2_PKCS11_STORE=/var/lib/tpm2_pkcs11
mkdir -p $TPM2_PKCS11_STORE
tpm2_ptool init --path=$TPM2_PKCS11_STORE
</pre>
<p><b>Step 2: Create a new PKCS#11 token:</b></p> 
<pre>tpm2_ptool addtoken --pid=1 --sopin=&lt;sopin&gt; --userpin=&lt;userpin&gt; --label=swupdate
</pre>
<p><b>Step 3: Determine the slot-id assigned to the token:</b></p> 
<pre>pkcs11-tool --module /usr/lib/libtpm2_pkcs11.so --list-slots
</pre>
<p>The output lists all available slots with their slot IDs, for example:</p> 
<pre>Available slots:
Slot 0 (0x1): swupdate
  token label        : swupdate
  ...
</pre>
<p><b>Step 4: Import the AES image-encryption key into the TPM-backed token:</b></p> 
<pre>echo -n &quot;390ad54490a4a5f53722291023c19e08ffb5c4677a59e958c96ffa6e641df040&quot; | xxd -p -r &gt; swupdate-aes-key.bin
pkcs11-tool --module /usr/lib/libtpm2_pkcs11.so --slot &lt;slot-id&gt; --login --pin &lt;userpin&gt; --write-object swupdate-aes-key.bin --id CAFEBABE --label swupdate-aes-key --type secrkey --key-type AES:32
rm swupdate-aes-key.bin
</pre>
<p><b>Step 5: Verify the key is accessible:</b></p> 
<pre>pkcs11-tool --module /usr/lib/libtpm2_pkcs11.so --slot &lt;slot-id&gt; --login --pin &lt;userpin&gt; --list-objects
</pre>
<h3>Configuring SWUpdate</h3>
<p>Create the key file with a PKCS#11 URL pointing to the TPM-backed slot and append the IV as the second field (replace <b>1</b> with the actual slot ID determined above):</p> 
<pre>pkcs11:slot-id=1;id=%CA%FE%BA%BE?pin-value=&lt;userpin&gt;&amp;module-path=/usr/lib/libtpm2_pkcs11.so 65D793B87B6724BB27954C7664F15FF3
</pre>
<p>Pass the key file to SWUpdate with the <b>-K</b> parameter as usual. Because the decryption key is sealed inside the TPM, access is subject to the TPM's own authorization policy in addition to the PKCS#11 user PIN.</p> <h2>ASYMMETRICALLY ENCRYPTED UPDATE IMAGES</h2>
<p>Asymmetrically encrypted update images are realized by an asymmetrical encrypted sw-description, making it possible to decrypt images device specific. The artifacts themselves are still encrypted symmetrically. An AES key must be provided in the sw-description. At the moment only Cryptographic Message Syntax (CMS) is available for asymmetic decryption.</p> <h3>Use Cases</h3> <ul> <li>Asymmetrically encrypted update images, with individual device key pairs, are inherently more secure than a purely symmetrical solution, because one compromised private device key does not affect the security of the others.</li> <li>If <b>CONFIG_SIGNED_IMAGES</b> is enabled too and a device's private key is compromised, the key pair can be excluded from the list of eligible devices for receiving new update images.</li> <li>The AES key can be securely <b>exchanged</b> with each new update image, as it is part of the sw-description, even in the absence of direct access to the device.</li>
</ul><h3>Create a Self-Signed Device Key Pair</h3>
<p>As an example, an elliptic curve key pair (PEM) is generated for a single device. These steps must be repeated for all other devices. An RSA key pair could be used in the same way.</p> 
<pre># Create a private key and a self-signed certificate
openssl ecparam -name secp521r1 -genkey -noout -out device-key-001.pem
openssl req -new -x509 -key device-key-001.pem -out device-cert-001.pem -subj &quot;/O=SWUpdate /CN=target&quot;
# Combine the private key and the certificate into a single file
# Note: The certificate is optional, but it speeds up key matching,
# especially when there are many different device keys.
cat device-key-001.pem device-cert-001.pem &gt; device-001.pem
</pre>
<h3>Symmetric Encryption of Artifacts</h3>
<p>Generate an AES key and IV, as familiar from symmetric image encryption. The encryption process for the artifacts remains unchanged.</p> <h3>Encryption of sw-description for Multiple Devices</h3>
<p>All device certificates togther are used for encryption.</p> 
<pre># Encrypt sw-description for multiple devices
openssl cms -encrypt -aes-256-cbc -in sw-description.in -out sw-description -outform DER $(printf ' -recip %q' certs/device-cert-*.pem)
</pre>
<p>Assume <i>sw-description.in</i> is the plaintext input and <i>sw-description</i> is the encrypted output. After <i>-recip</i>, a list of all device certificates is expected. One for each device you want to encrypt for.</p> <h3>Decryption of sw-description for a Single Device</h3>
<p>The combined key pair (private key and certificate) is used for decryption. SWUpdate handles the decryption process autonomously. Manually executing this step is not necessary and is provided here solely for development purposes.</p> 
<pre># Decrypt sw-description for a single device
openssl cms -decrypt -in sw-description  -out sw-description.out -inform DER -inkey device-privatekey-001.pem -recip device-cert-001.pem
</pre>
<p>Assume <i>sw-description</i> is the encrypted sw-description and <i>sw-description.out</i> is the plaintext output. The device private key is required for decryption, while the certificate itself is optional, but helps speed up the key matching process.</p> <h3>Example Asymmetrically Encrypted Image</h3>
<p>The image artifacts should be symmetrically encrypted and signed in advance. Now, create a plain <i>sw-description.in</i> file. The attributes: <b>encrypted</b>, <b>aes-key</b> and <b>ivt</b> are necessary for artifact decryption. It is okay that the AES key is included here, because the sw-description file will be encrypted afterwards.</p> 
<pre>software =
{
    version = &quot;1.0.0&quot;;
    images: ({
        filename = &quot;rootfs.ext4.enc&quot;;
        device = &quot;/dev/mmcblk0p3&quot;;
        sha256 = &quot;131159df3a4efaa890ff80173664a125c496c458dd432a8a6acae18872e35822&quot;;
        encrypted = &quot;aes-cbc&quot;;  // former: encrypted = true;
        aes-key = &quot;ed73b9d3bf9c655d5a0b04836d8be48660a4a4bb6f4aa07c6778e00e342881ac&quot;;
        ivt = &quot;ea34a55a0c3476ed78f238ac87a7970c&quot;;
    });
}
</pre>
<p>Sign <i>sw-description.in</i> and create the signature file <i>sw-description.sig</i>:</p> 
<pre>openssl cms -sign -in sw-description.in -out sw-description.sig -signer signing-cert.pem -inkey signing-key.pem -outform DER -nosmimecap -binary
</pre>
<p>Asymmetrically encrypt the <i>sw-description</i> for multiple devices:</p> 
<pre>openssl cms -encrypt -aes-256-cbc -in sw-description.in -out sw-description -outform DER $(printf ' -recip %q' certs/device-cert-*.pem)
</pre>
<p>Create the new update image (SWU):</p> 
<pre>#!/bin/sh
FILES=&quot;sw-description sw-description.sig rootfs.ext4.enc&quot;
for i in $FILES; do
    echo $i;done | cpio -ov -H crc &gt;  firmware.swu
</pre>
<h3>Running SWUpdate with Asymmetrically Encrypted Images</h3>
<p>Asymmetric encryption support can be enabled by configuring the compile-time option <b>CONFIG_ASYM_ENCRYPTED_SW_DESCRIPTION</b>, which depends on <b>CONFIG_ENCRYPTED_SW_DESCRIPTION</b>. To pass the combined key pair (PEM) generated earlier to SWUpdate, use the <b>-K</b> argument. Alternatively, use the <b>decryption-key</b> parameter in the <b>swupdate.cfg</b>.</p> <h3>Security Considerations</h3> <ul> <li>Ideally, generate the private key on the device during factory provisioning, ensuring it never leaves the device. Only the public certificate leaves the device for encrypting future update packages.</li> <li>This feature should be used in conjunction with signature verification (<b>CONFIG_SIGNED_IMAGES</b>) to ensure data integrity. In principle, anyone with the corresponding device certificate can create update packages.</li> <li>As a side effect, the size of the update package may significantly increase in a large-scale deployment. To enhance scalability, consider using group keys. Smaller groups should be preferred over larger ones. For example, 1000 device keys (using secp521r1) increase the sw-description size to 0.35 MB. This means that by forming groups of 1000, it is possible to support 1 million devices. Alternatively, groups of 100 increase the sw-description size to 3.5 MB accordingly.</li> <li>Exchange the AES key in the sw-description with each update package.</li> <li>Avoid encrypting new update packages for compromised devices, if there is no direct access to the device or if unauthorized users have access to new update packages.</li>
</ul><h2>HANDLERS</h2> <h3>Overview</h3>
<p>It is quite difficult to foresee all possible installation cases. Instead of trying to find all use cases, SWUpdate let the developer free to add his own installer (that is, a new <b>handler</b>), that must be responsible to install an image of a certain type. An image is marked to be of a defined type to be installed with a specific handler.</p>
<p>The parser make the connection between 'image type' and 'handler'. It fills a table containing the list of images to be installed with the required handler to execute the installation. Each image can have a different installer.</p> <h3>Supplied handlers</h3> <dl> 
<dt><b>In mainline there are the handlers for the most common cases. They include:</b></dt> 

</dl> <ul> <li>flash devices in raw mode (both NOR and NAND)</li> <li>UBI volumes</li> <li>UBI volumes partitioner</li> <li>raw flashes handler (NAND, NOR, SPI-NOR, CFI interface)</li> <li>disk partitioner</li> <li>raw devices, such as a SD Card partition</li> <li>bootloader (U-Boot, GRUB, EFI Boot Guard) environment</li> <li>Lua scripts handler</li> <li>shell scripts handler</li> <li>rdiff handler</li> <li>readback handler</li> <li>archive (zo, tarballs) handler</li> <li>remote handler</li> <li>microcontroller update handler</li>
</ul>
<p>For example, if an image is marked to be updated into a UBI volume, the parser must fill a supplied table setting &quot;ubi&quot; as required handler, and filling the other fields required for this handler: name of volume, size, and so on.</p> <h3>Creating own handlers</h3>
<p>SWUpdate can be extended with new handlers. The user needs to register his own handler with the core and he must provide the callback that SWUpdate uses when an image required to be installed with the new handler.</p>
<p>The prototype for the callback is:</p> 
<pre>int my_handler(struct img_type *img,
        void __attribute__ ((__unused__)) *data)
</pre>
<p>The most important parameter is the pointer to a struct img_type. It describes a single image and inform the handler where the image must be installed. The file descriptor of the incoming stream set to the start of the image to be installed is also part of the structure.</p>
<p>The structure <i>img_type</i> contains the file descriptor of the stream pointing to the first byte of the image to be installed. The handler must read the whole image, and when it returns back SWUpdate can go on with the next image in the stream.</p>
<p>The data parameter is usually a pointer that was registered with the handler. For script handlers it is instead a pointer to a <b>struct</b> <b>script_handler_data</b> which contains a <b>script_fn</b> enum value, indicating the current installation phase, and the registered data pointer.</p>
<p>SWUpdate provides a general function to extract data from the stream and copy to somewhere else:</p> 
<pre>int copyfile(int fdin, int fdout, int nbytes, unsigned long *offs,
        int skip_file, int compressed, uint32_t *checksum, unsigned char *hash);
</pre>
<p>fdin is the input stream, that is img-&gt;fdin from the callback. The <i>hash</i>, in case of signed images, is simply passed to copyfile() to perform the check, exactly as the <i>checksum</i> parameter. copyfile() will return an error if checksum or hash do not match. The handler does not need to bother with them. How the handler manages the copied data, is specific to the handler itself. See supplied handlers code for a better understanding.</p>
<p>The handler's developer registers his own handler with a call to:</p> 
<pre>__attribute__((constructor))
void my_handler_init(void)
{
        register_handler(&quot;mytype&quot;, my_handler, my_mask, data);
}
</pre>
<p>SWUpdate uses the gcc constructors, and all supplied handlers are registered when SWUpdate is initialized.</p>
<p>register_handler has the syntax:</p> 
<pre>register_handler(my_image_type, my_handler, my_mask, data);
</pre>
<p>Where:</p> <ul> <li>my_image_type : string identifying the own new image type.</li> <li>my_handler : pointer to the installer to be registered.</li> <li>my_mask : <b>HANDLER_MASK</b> enum value(s) specifying what input type(s) my_handler can process.</li> <li>data : an optional pointer to an own structure, that SWUpdate saves in the handlers' list and pass to the handler when it will be executed.</li>
</ul><h3>Dummy Handler</h3>
<p>The always built-in and aptly named dummy handler copies the artifact to <b>/dev/null</b>, effectively skipping it and advancing to the next artifact, if any.</p> <h3>UBI Volume Handler</h3>
<p>The UBI volume handler will update UBI volumes without changing the layout on the storage. Therefore, volumes must be created/adjusted beforehand. This can be done using the <b>partitions</b> tag (see partitions : UBI layout).</p>
<p>The UBI volume handler will search for volumes in all MTD devices (unless blacklisted, see UBIBLACKLIST) to find the volume into which the image shall be installed. For this reason, <b>volume names must be</b> <b>unique</b> within the system. Two volumes with the same name are not supported and will lead to unpredictable results (SWUpdate will install the image to the first volume with that name it finds, which may not be right one!).</p>
<p>When updating volumes, it is guaranteed that erase counters are preserved and not lost. The behavior of updating is identical to that of the <b>ubiupdatevol(1)</b> tool from mtd-utils. In fact, the same library from mtd-utils (libubi) is reused by SWUpdate.</p> <h3>atomic volume renaming</h3>
<p>The UBI volume handler has basic support for carrying out atomic volume renames by defining the <b>replaces</b> property, which must contain a valid UBI volume name. After successfully updating the image to <b>volume</b>, an atomic swap of the names of <b>volume</b> and <b>replaces</b> is done. Consider the following example</p> 
<pre>{
        filename =&quot;u-boot.img&quot;;
        volume =&quot;u-boot_r&quot;;
        properties: {
                replaces = &quot;u-boot&quot;;
        }
}
</pre>
<p>After u-boot.img is successfully installed into the volume &quot;u-boot_r&quot;, the volume &quot;u-boot_r&quot; is renamed to &quot;u-boot&quot; and &quot;u-boot&quot; is renamed to &quot;u-boot_r&quot;.</p>
<p>This mechanism allows one to implement a simple double copy update approach without the need of shared state with the bootloader. For example, the U-Boot SPL can be configured to always load U-Boot from the volume <b>u-boot</b> without the need to access the environment. The volume replace functionality will ensure that this volume name always points to the currently valid volume.</p>
<p>However, please note the following limitations:</p> <ul> <li>Currently the rename takes place after <i>each</i> image was installed successfully. Hence, it only makes sense to use this feature for images that are independent of the other installed images. A typical example is the bootloader. This behavior may be modified in the future to only carry out one atomic rename after all images were installed successfully.</li> <li>Atomic renames are only possible and permitted for volumes residing on the same UBI device.</li>
</ul><p>There is a handler ubiswap that allow one to do an atomic swap for several ubi volume after all the images were flashed. This handler is a script for the point of view of SWUpdate, so the node that provide it the data should be added in the section scripts.</p> 
<pre>scripts: (
        {
                type = &quot;ubiswap&quot;;
                properties: {
                        swap-0 = [ &quot;boot&quot; , &quot; boot_r&quot; ];
                        swap-1 = [ &quot;kernel&quot; , &quot;kernel_r&quot; ];
                        swap-2 = [ &quot;rootfs&quot; , &quot;rootfs_r&quot; ];
                },
        },
);
</pre>
<p>WARNING: if you use the property replaces on an ubi volume that is also used with the handler ubiswap, this ubi volume will be swapped twice. It's probably not what you want ...</p> <h3>volume auto resize</h3>
<p>The UBI volume handler has support to auto resize before flashing an image with the property <b>auto-resize</b>. When this property is set on an image, the ubi volume is resized to fit exactly the image.</p> 
<pre>{
        filename = &quot;u-boot.img&quot;;
        device = &quot;mtd0&quot;;
        volume = &quot;u-boot_r&quot;;
        properties: {
                auto-resize = &quot;true&quot;;
        }
}
</pre>
<p>WARNING: when this property is used, the device must be defined.</p> <h3>volume always remove</h3>
<p>The UBI volume handler has support to always remove ubi volume before flashing with the property <b>always-remove</b>. When this property is set on an image, the ubi volume is always removed. This property should be used with property <b>auto-resize</b>.</p> 
<pre>{
        filename = &quot;u-boot.img&quot;;
        device = &quot;mtd0&quot;;
        volume = &quot;u-boot_r&quot;;
        properties: {
                always-remove = &quot;true&quot;;
                auto-resize = &quot;true&quot;;
        }
}
</pre>
<h3>size properties</h3>
<p>Due to a limit in the Linux kernel API for UBI volumes, the size reserved to be written on disk should be declared before actually writing anything. Unfortunately, the size of an encrypted or compressed image is not known until the decryption or decompression finished. This prevents correct declaration of the file size to be written on disk.</p>
<p>For this reason UBI images can declare the special properties &quot;decrypted-size&quot; or &quot;decompressed-size&quot; like this:</p> 
<pre>images: ( {
                filename = &quot;rootfs.ubifs.enc&quot;;
                volume = &quot;rootfs&quot;;
                encrypted = true;
                properties: {
                        decrypted-size = &quot;104857600&quot;;
                }
        },
        {
                filename = &quot;homefs.ubifs.gz&quot;;
                volume = &quot;homefs&quot;;
                compressed = &quot;zlib&quot;;
                properties: {
                        decompressed-size = &quot;420000000&quot;;
                }
        }
);
</pre>
<p>The real size of the image should be calculated and written to the sw-description before assembling the cpio archive. In this example, 104857600 is the size of the rootfs after the decryption: the encrypted size is by the way larger. The decompressed size is of the homefs is 420000000.</p>
<p>The sizes are bytes in decimal notation.</p> <h3>Lua Handlers</h3>
<p>In addition to the handlers written in C, it is possible to extend SWUpdate with handlers written in Lua that get loaded at SWUpdate startup. The Lua handler source code file may either be embedded into the SWUpdate binary via the <b>CONFIG_EMBEDDED_LUA_HANDLER</b> config option or has to be installed on the target system in Lua's search path as <b>swupdate_handlers.lua</b> so that it can be loaded by the embedded Lua interpreter at run-time.</p>
<p>In analogy to C handlers, the prototype for a Lua handler is</p> 
<pre>--- Lua Handler.
--
--- @param  image  img_type  Lua equivalent of `struct img_type`
--- @return number           # 0 on success, 1 on error
function lua_handler(image)
    ...
end
</pre>
<p>where <b>image</b> is a Lua table (with attributes according to sw-description's attribute reference) that describes a single artifact to be processed by the handler (also see the Lua Handler Interface Specification in <b>handlers/swupdate.lua</b>, reproduced for convenience in Section Lua Handler Interface Specification).</p>
<p>Note that dashes in the attributes' names are replaced with underscores for the Lua domain to make them idiomatic, e.g., <b>installed-directly</b> becomes <b>installed_directly</b> in the Lua domain.</p>
<p>For a script handler written in Lua, the prototype is</p> 
<pre>--- Lua Handler.
--
--- @param  image     img_type  Lua equivalent of `struct img_type`
--- @param  scriptfn  string    Type, one of `preinst` or `postinst`
--- @return number              # 0 on success, 1 on error
function lua_handler(image, scriptfn)
    ...
end
</pre>
<p>where <b>scriptfn</b> is either <b>&quot;preinst&quot;</b> or <b>&quot;postinst&quot;</b>.</p>
<p>To register a Lua handler, the <b>swupdate</b> module provides the <b>swupdate.register_handler()</b> method that takes the handler's name, the Lua handler function to be registered under that name, and, optionally, the types of artifacts for which the handler may be called. If the latter is not given, the Lua handler is registered for all types of artifacts. The following call registers the above function <b>lua_handler</b> as <i>my_handler</i> which may be called for images:</p> 
<pre>swupdate.register_handler(&quot;my_handler&quot;, lua_handler, swupdate.HANDLER_MASK.IMAGE_HANDLER)
</pre>
<p>A Lua handler may call C handlers (&quot;chaining&quot;) via the <b>swupdate.call_handler()</b> method. The callable and registered C handlers are available (as keys) in the table <b>swupdate.handler</b>. The following Lua code is an example of a simple handler chain-calling the <b>rawfile</b> C handler:</p> 
<pre>--- Lua Handler.
--
--- @param  image  img_type  Lua equivalent of `struct img_type`
--- @return number           # 0 on success, 1 on error
function lua_handler(image)
    if not swupdate.handler[&quot;rawfile&quot;] then
        swupdate.error(&quot;rawfile handler not available&quot;)
        return 1
    end
    image.path = &quot;/tmp/destination.path&quot;
    local err, msg = swupdate.call_handler(&quot;rawfile&quot;, image)
    if err ~= 0 then
        swupdate.error(string.format(&quot;Error chaining handlers: %s&quot;, msg))
        return 1
    end
    return 0
end
</pre>
<p>Note that when chaining handlers and calling a C handler for a different type of artifact than the Lua handler is registered for, the <b>image</b> table's values must satisfy the called C handler's expectations: Consider the above Lua handler being registered for &quot;images&quot; (<b>swupdate.HANDLER_MASK.IMAGE_HANDLER</b>) via the <b>swupdate.register_handler()</b> call shown above. As per the sw-description's attribute reference, the &quot;images&quot; artifact type doesn't have the <b>path</b> attribute but the &quot;file&quot; artifact type does. So, for calling the <b>rawfile</b> handler, <b>image.path</b> has to be set prior to chain-calling the <b>rawfile</b> handler, as done in the example above. Usually, however, no such adaptation is necessary if the Lua handler is registered for handling the type of artifact that <b>image</b> represents.</p>
<p>In addition to calling C handlers, the <b>image</b> table passed as parameter to a Lua handler has a <b>image:copy2file()</b> method that implements the common use case of writing the input stream's data to a file, which is passed as this method's argument. On success, <b>image:copy2file()</b> returns <b>0</b> or <b>-1</b> plus an error message on failure. The following Lua code is an example of a simple handler calling <b>image:copy2file()</b>:</p> 
<pre>--- Lua Handler.
--
--- @param  image  img_type  Lua equivalent of `struct img_type`
--- @return number           # 0 on success, 1 on error
function lua_handler(image)
    local err, msg = image:copy2file(&quot;/tmp/destination.path&quot;)
    if err ~= 0 then
        swupdate.error(string.format(&quot;Error calling copy2file: %s&quot;, msg))
        return 1
    end
    return 0
end
</pre>
<p>Beyond using <b>image:copy2file()</b> or chain-calling C handlers, the <b>image</b> table passed as parameter to a Lua handler has a <b>image:read(&lt;callback()&gt;)</b> method that reads from the input stream and calls the Lua callback function <b>&lt;callback()&gt;</b> for every chunk read, passing this chunk as parameter. On success, <b>0</b> is returned by <b>image:read()</b>. On error, <b>-1</b> plus an error message is returned. The following Lua code is an example of a simple handler printing the artifact's content:</p> 
<pre>--- Lua Handler.
--
--- @param  image  img_type  Lua equivalent of `struct img_type`
--- @return number           # 0 on success, 1 on error
function lua_handler(image)
    err, msg = image:read(function(data) print(data) end)
    if err ~= 0 then
        swupdate.error(string.format(&quot;Error reading image: %s&quot;, msg))
        return 1
    end
    return 0
end
</pre>
<p>Using the <b>image:read()</b> method, an artifact's contents may be (post-)processed in and leveraging the power of Lua without relying on preexisting C handlers for the purpose intended.</p>
<p>Just as C handlers, a Lua handler must consume the artifact described in its <b>image</b> parameter so that SWUpdate can continue with the next artifact in the stream after the Lua handler returns. Chaining handlers, calling <b>image:copy2file()</b>, or using <b>image:read()</b> satisfies this requirement.</p>
<p>The <b>swupdate</b> Lua module interface specification that details what functionality is made available to Lua handlers by SWUpdate's <b>corelib/lua_interface.c</b> is found in <b>handlers/swupdate.lua</b>. It serves as reference, for mocking purposes, and type checking thanks to the EmmyLua-inspired annotations.</p>
<p>Note that although the dynamic nature of Lua handlers would technically allow one to embed them into a to be processed <b>.swu</b> image, this is not implemented as it carries some security implications since the behavior of SWUpdate is changed dynamically.</p> <h3>Lua Handler Interface Specification</h3> 
<pre>--[[
    SWUpdate Lua Handler Interface.
    Interface specification for the Lua module
    provided by SWUpdate to Lua Handlers.
    See: corelib/lua_interface.c
    Copyright (C) 2022, Siemens AG
    Author: Christian Storm &lt;christian.storm@siemens.com&gt;
    SPDX-License-Identifier: GPL-2.0-or-later
--]]
---@diagnostic disable: missing-return
---@diagnostic disable: unused-local
-- luacheck: no unused args
--- SWUpdate Lua Handler Module.
--- @class swupdate
local swupdate = {}
--- @enum swupdate.RECOVERY_STATUS
--- Lua equivalent of `RECOVERY_STATUS` as in `include/swupdate_status.h`.
swupdate.RECOVERY_STATUS = {
    IDLE       = 0,
    START      = 1,
    RUN        = 2,
    SUCCESS    = 3,
    FAILURE    = 4,
    DOWNLOAD   = 5,
    DONE       = 6,
    SUBPROCESS = 7,
    PROGRESS   = 8
}
--- Lua equivalent of `ERROR(format, ...)`.
--- @param format  string  Format string
--- @param ...     any     Varargs as referenced in format string
swupdate.error = function(format, ...) end
--- Lua equivalent of `TRACE(format, ...)`.
--- @param format  string  Format string
--- @param ...     any     Varargs as referenced in format string
swupdate.trace = function(format, ...) end
--- Lua equivalent of `INFO(format, ...)`.
--- @param format  string  Format string
--- @param ...     any     Varargs as referenced in format string
swupdate.info  = function(format, ...) end
--- Lua equivalent of `WARN(format, ...)`.
--- @param format  string  Format string
--- @param ...     any     Varargs as referenced in format string
swupdate.warn  = function(format, ...) end
--- Lua equivalent of `DEBUG(format, ...)`.
--- @param format  string  Format string
--- @param ...     any     Varargs as referenced in format string
swupdate.debug = function(format, ...) end
--- Lua equivalent of `notify(PROGRESS, ..., msg)`.
--- @param msg    string        Message to send to progress interface
--- @param cause  number | nil  `progress_cause_t` value as defined in `include/progress_ipc.h`
swupdate.progress = function(msg, cause) end
--- Lua equivalent of `notify(status, error, INFOLEVEL, msg)`.
--- @param status  swupdate.RECOVERY_STATUS  Current status, one of `swupdate.RECOVERY_STATUS`'s values
--- @param error   number                    Error code
--- @param msg     string                    Message
swupdate.notify = function(status, error, msg) end
--- Report whether dry-run installation is performed.
--
--- @return boolean  # `true` if dry-run installation is performed, `false` otherwise
swupdate.is_dryrun = function() end
--- Update progress.
--
--- @param percent  number  Progress percent to set
swupdate.progress_update = function(percent) end
--- Mount a filesystem to a temporary mountpoint.
--
--- @param  device      string  Device to mount
--- @param  filesystem  string  Device's filesystem
--- @return string | nil        # Mountpoint for use with `swupdate.umount(target)`, `nil` on error
swupdate.mount = function(device, filesystem) end
--- Unmount a mountpoint returned by `swupdate.mount()`.
--
--- @param  target  string  Mountpoint to unmount
--- @return boolean | nil   # `true` if successful, `nil` on error
swupdate.umount = function(target) end
--- @enum swupdate.ROOT_DEVICE
--- Lua equivalent of `root_dev_type` as in `include/lua_util.h`.
swupdate.ROOT_DEVICE = {
    PATH      = 0,
    UUID      = 1,
    PARTUUID  = 2,
    PARTLABEL = 3
}
--- Current root device information.
--- @class swupdate.rootdev
--- @field type   swupdate.ROOT_DEVICE  Root device type, one of `swupdate.ROOT_DEVICE`'s values
--- @field value  string                Root device path
--- @field path   string                Full root device path, if identified, else nil
--- Get current root device.
--
--- @return swupdate.rootdev  # Table containing type, and (full) path to root device
swupdate.getroot = function() end
--- Get the HW boot device of an eMMC.
--
--- @param devicepath  string  Fully qualified device path
--- @return integer            # eMMC boot device number or `-1` on error
swupdate.emmcbootpart = function(devicepath) end
--- Table with major/minor numbers of the device on which the swupdate.stat()'d file resides.
--- @class swupdate.stat_dev
--- @field major  number  Major device number
--- @field minor  number  Minor device number
--- `struct stat`-alike Table.
--- @class swupdate.stat_info
--- @field mode          &quot;directory&quot;|&quot;named pipe&quot;|&quot;link&quot;|&quot;regular file&quot;|&quot;socket&quot;|&quot;block device&quot;|&quot;char device&quot;|&quot;unknown&quot;  File type and mode
--- @field dev           swupdate.stat_dev  ID of device containing file
--- @field ino           number             Inode number
--- @field nlink         number             Number of hard links
--- @field uid           number             User ID of owner
--- @field gid           number             Group ID of owner
--- @field rdev          swupdate.stat_dev  Device ID (if special file)
--- @field access        string             Time of last access, e.g., &quot;Wed Jun 30 21:49:08 1993&quot;
--- @field modification  string             Time of last modification, e.g., &quot;Wed Jun 30 21:49:08 1993&quot;
--- @field change        string             Time of last status change, e.g., &quot;Wed Jun 30 21:49:08 1993&quot;
--- @field size          number             Total size, in bytes
--- @field permissions   string             Unix file permissions string, e.g., &quot;rwxr-xr-x&quot;
--- @field blocks        number             Number of 512B blocks allocated
--- @field blksize       number             Block size for filesystem I/O
--- STAT(2) Wrapper.
--
--- @param  pathname  string          Retrieve information about the file `pathname`
--- @return swupdate.stat_info | nil  # `struct stat`-alike Table if successful, nil on error
swupdate.stat = function(pathname) end
--- Get SWUpdate's TMPDIRSCRIPT directory.
--
--- @return string  # TMPDIRSCRIPT directory
swupdate.tmpdirscripts = function() end
--- Get SWUpdate's TMPDIR directory.
--
--- @return string  # TMPDIR directory
swupdate.tmpdir = function() end
--- SWUpdate hardware information.
--- @class swupdate.hardware
--- @field boardname   string  SWUpdate's boardname
--- @field revision    string  SWUpdate's revision
--- Get SWUpdate hardware.
--
--- @return swupdate.hardware  # Table with 'boardname' and 'revision' fields
swupdate.get_hw = function() end
--- SWUpdate version information.
--- @class swupdate.version
--- @field [1]         number  SWUpdate's version
--- @field [2]         number  SWUpdate's patch level
--- @field version     number  SWUpdate's version
--- @field patchlevel  number  SWUpdate's patch level
--- Get SWUpdate version.
--
--- @return swupdate.version  # Table with 'version' and 'patchlevel' fields
swupdate.getversion = function() end
--- Get software Selection and Mode.
--
--- @return string  # Selection
--- @return string  # Mode
swupdate.get_selection = function() end
--- Get Linux Command Line Parameters
--
--- @return table  # Table with keys and values fields
swupdate.get_cmdline = function() end
--- Set Bootloader environment key=value.
--
--- @param key    string  Bootloader environment key to set
--- @param value  string  Value to set `key` to in bootloader environment
swupdate.set_bootenv = function(key, value) end
--- Get Bootloader environment key's value.
--
--- @param  key  string  Bootloader environment's key to get value from
--- @return string       # Bootloader environment key's value, empty if key absent
swupdate.get_bootenv = function(key) end
--- Get table with linux kernel command line
--
--- @return table       # Table with keys and value, for example t[root] return root device
swupdate.get_cmdline = function() end
--- @enum swupdate.HANDLER_MASK
--- Lua equivalent of `HANDLER_MASK` as in `include/handler.h`.
swupdate.HANDLER_MASK = {
    IMAGE_HANDLER      = 1,
    FILE_HANDLER       = 2,
    SCRIPT_HANDLER     = 4,
    BOOTLOADER_HANDLER = 8,
    PARTITION_HANDLER  = 16,
    NO_DATA_HANDLER    = 32,
    ANY_HANDLER        = 1 + 2 + 4 + 8 + 16 + 32
}
--- Register a Lua function as Handler implementation.
--
-- The signature of the function to be registered as Handler implementation is:
--
-- --- @param  image     img_type  Lua equivalent of `struct img_type`
-- --- @param  fn | nil  string    `preinst` or `postinst` for `SCRIPT_HANDLER`s, else nil
-- --- @return number    # 0 on success, 1 on error
-- function lua_handler(image, fn)
--     ...
-- end
--
--- @param name     string    Registered Handler's name
--- @param funcptr  function  Function to register as Handler implementation
--- @param mask     number    Type(s) for which to register the Handler, one or more ORed values of `swupdate.HANDLER_MASK`
swupdate.register_handler = function(name, funcptr, mask) end
--- Lua equivalent of `struct img_type {...}` as in `include/swupdate.h` plus `read()` and `copy2file()` functions.
--- @class img_type
--- @field name                  string    `sw-component` name to check with `sw-versions`
--- @field version               string    `sw-component` version to check with `sw-versions`
--- @field filename              string    File name in CPIO archive
--- @field volume                string    If handler is &quot;ubivol&quot;, the UBI volume name
--- @field type                  string    The Handler name
--- @field device                string    Device node to operate on for mounting, flashing, ...
--- @field path                  string    For FILE_HANDLERs: the relative destination path
--- @field mtdname               string    MTD device where image must be installed
--- @field data                  string    Handler-specific arbitrary data
--- @field filesystem            string    For FILE_HANDLERs: the filesystem to mount
--- @field ivt                   string    IVT of an encrypted artifact
--- @field installed_directly    boolean   Whether to stream image to `device` w/o temporary copy
--- @field install_if_different  boolean   Whether to compare `name` and `version` accordingly
--- @field install_if_higher     boolean   Whether to compare `name` and `version` accordingly
--- @field encrypted             boolean   Whether the artifact is encrypted
--- @field partition             boolean   Whether the artifact is a partitioner
--- @field script                boolean   Whether the artifact is a script
--- @field preserve_attributes   boolean   Whether to preserve attributes in archives
--- @field offset                number    Offset to seek to in artifact
--- @field size                  number    Artifact size
--- @field checksum              number    Computed checksum, read-only
--- @field skip                  number    `skip_t` enum number as in `include/swupdate.h`
--- @field compressed            string    `zlib`, `xz`, `zstd` or `lz4` (boolean value is deprecated)
--- @field properties            table     Properties Table equivalent as specified in `sw-description`
--- @field sha256                string    sha256 hash of the image, file, or script
local img_type = {
    --- Store the current image artifact to disk.
    --
    --- @param  self  img_type  This `img_type` instance
    --- @param  path  string    Path to store the current image artifact to
    --- @return number          # 0 on success, -1 on error
    --- @return string | nil    # nil on success, error message on failure
    ['copy2file'] = function(self, path) end,
    --- Process the current image artifact in Lua.
    --
    -- The `callback = function(chunk) ... end` is repeatedly called with
    -- chunked artifact data of type `string` in its `chunk` parameter as
    -- long as there is data available.
    -- The callback function must completely consume the artifact data so
    -- that SWUpdate can continue with the stream's next artifact after
    -- the Lua Handler returns.
    --
    --- @param  self      img_type                   This `img_type` instance
    --- @param  callback  fun(chunk: string):number  Callback that is fed the image artifact in chunks; return &lt; 0 on error.
    --- @return number              # 0 on success, -1 on error
    --- @return string | nil        # nil on success, error message on failure
    ['read'] = function(self, callback) end,
}
--- @class swupdate.handler
--- Chain-callable SWUpdate Handlers (Non-exhaustive).
--
-- Note: This list of built-in Handlers is non-exhaustive and
-- purely illustrative. At run-time, SWUpdate populates this
-- Table with the actually available Handlers according to its
-- compile-time configuration and Lua Handlers loaded.
--
--- @type table&lt;string, number&gt;
swupdate.handler = {
    --- Archive Handler (See: `handlers/archive_handler.c`).
    [&quot;archive&quot;]        = 1,
    --- `tar` Archive Handler (See: `handlers/archive_handler.c`).
    [&quot;tar&quot;]            = 1,
    --- Bootloader Handler (See: `handlers/boot_handler.c`).
    [&quot;bootloader&quot;]     = 1,
    --- &quot;dummy&quot; Handler (See: `handlers/dummy_handler.c`).
    [&quot;dummy&quot;]          = 1,
    --- Delta Handler (See: `handlers/delta_handler.c`).
    [&quot;delta&quot;]          = 1,
    --- Disk Format Handler (See: `handlers/diskformat_handler.c`).
    [&quot;diskformat&quot;]     = 1,
    --- Disk Partition Handler (See: `handlers/diskpart_handler.c`).
    [&quot;diskpart&quot;]       = 1,
    --- Toggle Boot Flag Handler (See: `handlers/diskpart_handler.c`).
    [&quot;toggleboot&quot;]     = 1,
    --- Flash Hamming1 Handler (See: `handlers/flash_hamming1_handler.c`).
    [&quot;flash-hamming1&quot;] = 1,
    --- Flash Handler (See: `handlers/flash_handler.c`).
    [&quot;flash&quot;]          = 1,
    --- Raw Image Handler (See: `handlers/raw_handler.c`).
    [&quot;raw&quot;]            = 1,
    --- Raw File Handler (See: `handlers/raw_handler.c`).
    [&quot;rawfile&quot;]        = 1,
    --- Raw Copy Handler (See: `handlers/raw_handler.c`).
    [&quot;rawcopy&quot;]        = 1,
    --- rdiff Image Handler (See: `handlers/rdiff_handler.c`).
    [&quot;rdiff_image&quot;]    = 1,
    --- rdiff File Handler (See: `handlers/rdiff_handler.c`).
    [&quot;rdiff_file&quot;]     = 1,
    --- Readback Handler (See: `handlers/readback_handler.c`).
    [&quot;readback&quot;]       = 1,
    --- Remote Handler (See: `handlers/remote_handler.c`).
    [&quot;remote&quot;]         = 1,
    --- SSBL Handler (See: `handlers/ssbl_handler.c`).
    [&quot;ssblswitch&quot;]     = 1,
    --- SWU Forward Handler (See: `handlers/swuforward_handler.c`).
    [&quot;swuforward&quot;]     = 1,
    --- UBI Volume Handler (See: `handlers/ubivol_handler.c`).
    [&quot;ubivol&quot;]         = 1,
    --- UBI Partition Handler (See: `handlers/ubivol_handler.c`).
    [&quot;ubipartition&quot;]   = 1,
    --- UBI Swap Handler (See: `handlers/ubivol_handler.c`).
    [&quot;ubiswap&quot;]        = 1,
    --- ucfw Handler (See: `handlers/ucfw_handler.c`).
    [&quot;ucfw&quot;]           = 1,
    --- Unique UUID Handler (See: `handlers/uniqueuuid_handler.c`).
    [&quot;uniqueuuid&quot;]     = 1,
}
--- Chain-call another Handler.
--
--- @param  handler  string    Chain-called Handler's name
--- @param  image    img_type  Lua equivalent of `struct img_type` as in `include/swupdate.h`
--- @return number             # 0 on success, 1 on failure
--- @return string | nil       # nil on success, error message on failure
swupdate.call_handler = function(handler, image) end
return swupdate
</pre>
<h3>Shell script handler</h3>
<p>This handler allows to run a shell script that is packed into the SWU. Please note that running a shell script opens a set of different security issues. Shell scripts are supported due to their large acceptance, but you should prefer Lua Scripts.</p>
<p>SWUpdate will run the binary shell &quot;/bin/sh&quot; to execute the script.</p> <h3>Lua script handler</h3>
<p>A Lua Script handler runs a script in Lua language. There are two possible ways to run the script:</p> <ul> <li>local: the script runs in own (isolated) Lua state that is created for the script. The script has access only to function defined inside the script or functions provided by external libraries, like the internal SWUpdate library called via &quot;require(swupdate)&quot;.</li> <li>global: SWUpdate create a Lua state at the beginning of an Update and this is valid until the update is terminated. In this case, the script has access to any function and structure that was defined during the update. For example, a function can be defined inside sw-description, and the script can call it.</li>
</ul>
<p>As default, each script runs in isolated / local Lua state. If the property &quot;global-state&quot; is set, then the common Lua state used for each Update transaction is taken.</p>
<p>Scripts ran in isolated context in previous versions. SWUpdate allocates a new Lua state, and import the basic libraries before loading the script. A script is then isolated, but it cannot access to function already loaded, or it is not possible to reuse functions from 2 or more scripts.</p>
<p>With the introduction of a per installation Lua state, Lua scripts can call functions already defined in previous scripts, or defined in sw-description. Because when a script is loaded, existing functions with the same name are overwritten, it was decided that functions in scripts must be unique, that is each function should be declared just once during an installation process.</p>
<p>This means that for global state, sw-description should contain the name of the function for each step (pre- , postinstall or postfailure) that should be called: the names preinst, postinst and postfailure are still valid in case the script runs with isolated state.</p>
<p>This allows also to load a script without executing if no functions are defined, and functions in the script can be called by later scripts.</p>
<p>Note that the handler will load the script in case of global state just once during the &quot;preinstall&quot; call. Later, it is assumed that functions will be already available.</p>
<p>Example:</p> 
<pre>scripts: (
    {
        filename = &quot;testscript.lua&quot;;
        type = &quot;lua&quot;;
        properties: {
            global-state = &quot;true&quot;;
            preinstall = &quot;pretest1&quot;;
        }
    },
    {
        filename = &quot;test2script.lua&quot;;
        type = &quot;lua&quot;;
        properties: {
            global-state = &quot;true&quot;;
            postinstall = &quot;posttest2&quot;;
            postfailure = &quot;failure&quot;;
        }
}
</pre>
<p>Two scripts are defined. Both are using the global Lua state. Functions in test2script can find and run functions defined in testscript.lua, because both are belonging to the same context. When preinstall scripts are called, only the function &quot;pretest1&quot; from the first script is called, because no function name is defined for this step with the following scripts.</p> <h3>Remote handler</h3>
<p>Remote handlers are thought for binding legacy installers without having the necessity to rewrite them in Lua. The remote handler forward the image to be installed to another process, waiting for an acknowledge to be sure that the image is installed correctly. The remote handler makes use of the zeromq library - this is to simplify the IPC with Unix Domain Socket. The remote handler is quite general, describing in sw-description with the &quot;data&quot; attribute how to communicate with the external process. The remote handler always acts as client, and try a connect() using the socket identified by the &quot;data&quot; attribute. For example, a possible setup using a remote handler could be:</p> 
<pre>images: (
        {
            filename = &quot;myimage&quot;&quot;;
            type = &quot;remote&quot;;
            data = &quot;test_remote&quot;;
         }
)
</pre>
<p>The connection is instantiated using the socket <b>test_remote</b> (according to the &quot;data&quot; field's value) in the directory pointed to by the environment variable <b>TMPDIR</b> with <b>/tmp</b> as fall-back if <b>TMPDIR</b> is not set. If <b>connect()</b> fails, the remote handler signals that the update is not successful. Each zeromq message from SWUpdate is a multi-part message split into two frames:</p> <ul> <li>first frame contains a string with a command.</li> <li>second frame contains data and can be of 0 bytes.</li>
</ul>
<p>There are currently just two possible commands: INIT and DATA. After a successful connect, SWUpdate sends the initialization string in the format:</p> 
<pre>INIT:&lt;size of image to be installed&gt;
</pre>
<p>The external installer is informed about the size of the image to be installed, and it can assign resources if it needs. It will answer with the string <i>ACK</i> or <i>NACK</i>. The first NACK received by SWUpdate will interrupt the update. After sending the INIT command, the remote handler will send a sequence of <i>DATA</i> commands, where the second frame in message will contain chunks of the image to be installed. It is duty of the external process to take care of the amount of data transferred and to release resources when the last chunk is received. For each DATA message, the external process answers with a <i>ACK</i> or <i>NACK</i> message.</p> <h3>SWU forwarder</h3>
<p>The SWU forwarder handler can be used to update other systems where SWUpdate is running. It can be used in case of master / slaves systems, where the master is connected to the network and the &quot;slaves&quot; are hidden to the external world. The master is then the only interface to the world. A general SWU can contain embedded SWU images as single artifacts, and the SWU handler will forward it to the devices listed in the description of the artifact. The handler can have a single &quot;url&quot; properties entry with an array of urls. Each url is the address of a secondary board where SWUpdate is running with webserver activated. The SWU handler expects to talk with SWUpdate's embedded webserver. This helps to update systems where an old version of SWUpdate is running, because the embedded webserver is a common feature present in all versions. The handler will send the embedded SWU to all URLs at the same time, and setting <b>installed-directly</b> is supported by this handler. [image]</p>
<p>The following example shows how to set a SWU as artifact and enables the SWU forwarder:</p> 
<pre>images: (
        {
                filename = &quot;image.swu&quot;;
                type = &quot;swuforward&quot;;
                properties: {
                        url = [&quot;http://192.168.178.41:8080&quot;, &quot;http://192.168.178.42:8080&quot;];
                };
        });
</pre>
<p>The SWU forwarder can be used as generic uploader to an URL. This is requires to enable Lua support. The back channel should still run via Websocket, if the connected server should communicate a progress status. The handler allows to link an own Lua code that is able to parse the incoming data, and report an error. The <i>properties field</i> should contain the name of the Lua function that should be called to parse the answer from the remote system. Note that the data passed to Lua is converted to a string (and null terminated).</p> 
<pre>images: (
        {
                filename = &quot;image.swu&quot;;
                type = &quot;swuforward&quot;;
                properties: {
                        url = [&quot;http://192.168.178.41&quot;, &quot;http://192.168.178.42];
                        parser-function = &quot;parse_answer&quot;;
                };
        });
</pre>
<p>The parser function should be already loaded. The Lua function receives as input a string with the data received via the Websocket back channel. The function will read the data and return a single scalar value of swupdate_status, that is one of swupdate.RECOVERY_STATUS.*. Example:</p> 
<pre>function parse_answer(s)
        if string.match (s, 'SUCCESS') then
                return swupdate.RECOVERY_STATUS.SUCCESS
        end
        if string.match (s, 'FAILURE') then
                return swupdate.RECOVERY_STATUS.FAILURE
        end
        return swupdate.RECOVERY_STATUS.RUN
end&quot;;
</pre>
<p>The handler evaluates the return value, and stops when one of SUCCESS or FAILURE is returned.</p>
<p>If no parser-function is passed, the handler will run the internal parser used to connect remote SWUpdate systems, and expects to see a JSON message sent by the Mongoose Webserver.</p> <h3>rdiff handler</h3>
<p>The rdiff handler adds support for applying binary delta patches generated by librsync's &lt;http://librsync.sourcefrog.net/&gt; rdiff tool.</p>
<p>Naturally, the smaller the difference between the diff's source and target, the more effective is using this handler rather than shipping the full target, e.g., via the image handler. Hence, the most prominent use case for the rdiff handler is when having a read-only root filesystem and applying a small update like security fixes or feature additions. If the sweet spot is crossed, an rdiff patch may even exceed the full target's size due to necessary patch metadata. Also note that in order to be most effective, an image to be processed with rdiff should be built deterministic (see reproducible-builds.org &lt;https://reproducible-builds.org&gt;).</p>
<p>The rdiff algorithm requires no resources whatsoever on the device as the patch is fully computed in the backend. Consequently, the backend has to have knowledge of the current software running on the device in order to compute a sensible patch. Alike, the patch has to be applied on the device to an unmodified source as used in the backend for patch computation. This property is in particular useful for resource-constrained devices as there's no need for the device to, e.g., aid in the difference computation.</p>
<p>First, create the signature of the original (base) file via <b>rdiff signature &lt;basefile&gt; &lt;signaturefile&gt;</b>. Then, create the delta file (i.e., patch) from the original base file to the target file via <b>rdiff delta &lt;signaturefile&gt; &lt;targetfile&gt; &lt;deltafile&gt;</b>. The <b>&lt;deltafile&gt;</b> is the artifact to be applied via this handler on the device. Essentially, it mimics running <b>rdiff patch &lt;basefile&gt; &lt;deltafile&gt; &lt;targetfile&gt;</b> on the device. Naturally for patches, the very same <b>&lt;basefile&gt;</b> has to be used for creating as well as for applying the patch to.</p>
<p>This handler registers itself for handling files and images. An exemplary sw-description fragment for the files section is</p> 
<pre>files: (
    {
        type = &quot;rdiff_file&quot;
        filename = &quot;file.rdiff.delta&quot;;
        path = &quot;/usr/bin/file&quot;;
    }
);
</pre>
<p>Note that the file referenced to by <b>path</b> serves as <b>&lt;basefile&gt;</b> and gets replaced by a temporary file serving as <b>&lt;targetfile&gt;</b> while the rdiff patch processing.</p>
<p>An exemplary sw-description fragment for the images section is</p> 
<pre>images: (
    {
        type = &quot;rdiff_image&quot;;
        filename = &quot;image.rdiff.delta&quot;;
        device = &quot;/dev/mmcblk0p2&quot;;
        properties: {
            rdiffbase = [&quot;/dev/mmcblk0p1&quot;];
        };
    }
);
</pre>
<p>Here, the property <b>rdiffbase</b> qualifies the <b>&lt;basefile&gt;</b> while the <b>device</b> attribute designates the <b>&lt;targetfile&gt;</b>. Note that there's no support for the optional <b>offset</b> attribute in the <b>rdiff_image</b> handler as there's currently no apparent use case for it and skipping over unchanged content is handled well by the rdiff algorithm.</p> <h3>ucfw handler</h3>
<p>This handler allows one to update the firmware on a microcontroller connected to the main controller via UART. Parameters for setup are passed via sw-description file. Its behavior can be extended to be more general. The protocol is ASCII based. There is a sequence to be done to put the microcontroller in programming mode, after that the handler sends the data and waits for an ACK from the microcontroller.</p>
<p>The programming of the firmware shall be:</p> <dl> 
<dt>1.</dt> 
<dd>Enter firmware update mode (bootloader)</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Set &quot;reset line&quot; to logical &quot;low&quot;</dd> 
<dt>2.</dt> 
<dd>Set &quot;update line&quot; to logical &quot;low&quot;</dd> 
<dt>3.</dt> 
<dd>Set &quot;reset line&quot; to logical &quot;high&quot;</dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>Send programming message</dd>
</dl>
<pre>$PROG;&lt;&lt;CS&gt;&gt;&lt;CR&gt;&lt;LF&gt;
</pre>
<p>to the microcontroller. (microcontroller will remain in programming state)</p> <dl> 
<dt>3.</dt> 
<dd>microcontroller confirms with</dd>
</dl>
<pre>$READY;&lt;&lt;CS&gt;&gt;&lt;CR&gt;&lt;LF&gt;
</pre>
<dl> 
<dt>4.</dt> 
<dd>Data transmissions package based from mainboard to microcontroller package definition:</dd>
</dl> <ul> <li>within a package the records are sent one after another without the end of line marker &lt;CR&gt;&lt;LF&gt;</li> <li>the package is completed with &lt;CR&gt;&lt;LF&gt;</li>
</ul>
<dl> 
<dt>5.</dt> 
<dd>The microcontroller requests the next package with $READY;&lt;&lt;CS&gt;&gt;&lt;CR&gt;&lt;LF&gt;</dd> 
<dt>6.</dt> 
<dd>Repeat step 4 and 5 until the complete firmware is transmitted.</dd> 
<dt>7.</dt> 
<dd>The keypad confirms the firmware completion with $COMPLETED;&lt;&lt;CS&gt;&gt;&lt;CR&gt;&lt;LF&gt;</dd> 
<dt>8.</dt> 

</dl> <dl> 
<dt><b>Leave firmware update mode</b></dt> 

</dl> <dl> 
<dt>1.</dt> 
<dd>Set &quot;Update line&quot; to logical &quot;high&quot;</dd> 
<dt>2.</dt> 
<dd>Perform a reset over the &quot;reset line&quot;</dd>
</dl>
<p>&lt;&lt;CS&gt;&gt; : checksum. The checksum is calculated as the two's complement of the modulo-256 sum over all bytes of the message string except for the start marker &quot;$&quot;. The handler expects to get in the properties the setup for the reset and prog gpios. They should be in this format:</p> 
<pre>properties = {
        reset = &quot;&lt;gpiodevice&gt;:&lt;gpionumber&gt;:&lt;activelow&gt;&quot;;
        prog = &quot;&lt;gpiodevice&gt;:&lt;gpionumber&gt;:&lt;activelow&gt;&quot;;
}
</pre>
<p>Example:</p> 
<pre>images: (
    {
        filename = &quot;microcontroller-image&quot;;
        type = &quot;ucfw&quot;;
        device = &quot;/dev/ttymxc5&quot;;
        properties: {
            reset =  &quot;/dev/gpiochip0:38:false&quot;;
            prog =  &quot;/dev/gpiochip0:39:false&quot;;
        };
    }
);
</pre>
<h3>SSBL Handler</h3>
<p>This implements a way to switch two software sets using a duplicated structure saved on the flash (currently, only NOR flash is supported). Each of the two structures contains address and size of the image to be loaded by a first loader. A field contain the &quot;age&quot;, and it is incremented after each switch to show which is the active set.</p> <h3>Structure of SSBL Admin</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SSBL Magic Number (29 bit)Name</td> <td>Age (3 bit)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Image Address Offset</td> </tr> <tr> <td style="border-right-style: solid;">Image Size</td> </tr>
</table>
<p>The handler implements a post install script. First, it checks for consistency the two structures and find the active reading the first 32 bit value with a magic number and the age. It increments the age and saves the new structure in the inactive copy. After a reboot, the loader will check it and switch the software set.</p> 
<pre>scripts: (
        {
                type = &quot;ssblswitch&quot;;
                properties: {
                        device = [&quot;mtdX&quot;, &quot;mtdY&quot;];
                        offset = [&quot;0&quot;, &quot;0&quot;];
                        imageoffs = [&quot;0x780000&quot;,  &quot;0xA40000&quot;];
                        imagesize = [&quot;0x800000&quot;, &quot;0x800000&quot;];
                }
}
</pre>
<p>Properties in sw-description are all mandatory. They define where the SSBL Administration data are stored for both sets. Each properties is an array of two entries, containing values for each of the two SSBL administration.</p> <h3>Properties for SSBL handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">device</td> <td style="border-right-style: solid;">string</td> <td>MTD device where the SSBL Admin Header is stored</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">hex</td> <td>Offset of SSBL header inside the MTD device</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">imageoffset</td> <td style="border-right-style: solid;">hex</td> <td>Offset of the image to be loaded by a bootloader when this SSBL is set.</td> </tr> <tr> <td style="border-right-style: solid;">imagesize</td> <td style="border-right-style: solid;">hex</td> <td>Size of the image to be loaded by a bootloader when this SSBL is set.</td> </tr>
</table> <h3>Readback Handler</h3>
<p>To verify that an image was written properly, this readback handler calculates the sha256 hash of a partition (or part of it) and compares it against a given hash value.</p>
<p>The following example explains how to use this handler:</p> 
<pre>scripts: (
{
    device = &quot;/dev/mmcblk2p1&quot;;
    type = &quot;readback&quot;;
    properties: {
        sha256 = &quot;e7afc9bd98afd4eb7d8325196d21f1ecc0c8864d6342bfc6b6b6c84eac86eb42&quot;;
        size = &quot;184728576&quot;;
        offset = &quot;0&quot;;
    };
}
);
</pre>
<p>Properties <b>size</b> and <b>offset</b> are optional, all the other properties are mandatory.</p> <h3>Properties for readback handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">device</td> <td style="border-right-style: solid;">string</td> <td>The partition which shall be verified.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">type</td> <td style="border-right-style: solid;">string</td> <td>Identifier for the handler.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sha256</td> <td style="border-right-style: solid;">string</td> <td>Expected sha256 hash of the partition.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">size</td> <td style="border-right-style: solid;">string</td> <td>Data size (in bytes) to be verified. If 0 or not set, the handler will get the partition size from the device.</td> </tr> <tr> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">string</td> <td>Offset (in bytes) to the start of the partition. If not set, default value 0 will be used.</td> </tr>
</table> <h3>Copy handler</h3>
<p>The copy handler copies one source to a destination. It is a script handler, and no artifact in the SWU is associated with the handler. It can be used to copy configuration data, or parts that should be taken by the current installation. It requires the mandatory property (<i>copyfrom</i>), while device contains the destination path. The handler performs a byte copy, and it does not matter which is the source - it can be a file or a partition. An optional <i>type</i> field can set if the handler is active as pre or postinstall script. If not set, the handler is called twice.</p> <h3>Attributes for copy handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">device</td> <td style="border-right-style: solid;">string</td> <td>If set, it is the destination.</td> </tr> <tr> <td style="border-right-style: solid;">type</td> <td style="border-right-style: solid;">string</td> <td>One of &quot;preinstall&quot; or &quot;postinstall&quot;</td> </tr>
</table> <h3>Properties for copy handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">size</td> <td style="border-right-style: solid;">string</td> <td>Data size (in bytes) to be copied. If 0 or not set, the handler will try to find the size from the device.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">offset</td> <td style="border-right-style: solid;">string</td> <td>Value in dec or hex with the offset to be set for the source file (to copy just a part).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">chain</td> <td style="border-right-style: solid;">string</td> <td>Handler to be called to install the data read from the &quot;copyfrom&quot; source.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">recursive</td> <td style="border-right-style: solid;">string</td> <td>Recursive copy if copyfrom is a directory (&quot;true&quot; or &quot;false&quot;)</td> </tr> <tr> <td style="border-right-style: solid;">create- destination</td> <td style="border-right-style: solid;">string</td> <td>Create the destination path if it does not exist (&quot;true&quot; or &quot;false&quot;)</td> </tr>
</table> 
<pre>scripts : (
        {
        device = &quot;/dev/mmcblk2p1&quot;;
        type = &quot;copy&quot;;
        properties : {
                copyfrom = &quot;/dev/mmcblk2p2&quot;;
                type = &quot;postinstall&quot;;
                chain = &quot;raw&quot;;
        }
}
</pre>
<h3>Bootloader handler</h3>
<p>The bootloader handler allows to set bootloader's environment with a file. The file should have the format:</p> 
<pre># Comments are allowed using the hash char
varname=value
</pre>
<p>Empty lines are skipped. This simplifies the update of the whole environment instead of setting each variable inside the &quot;bootenv&quot; section in sw-description. The property <i>nooverride</i> allows to skip variables that are already set in sw-description. If not set, variables set in bootenv are overwritten.</p> 
<pre>images: (
        {
                filename = &quot;uEnv.txt&quot;;
                type = &quot;bootloader&quot;;
                properties: {
                        nooverride = &quot;true&quot;;
                }
        }
);
bootenv: (
{
        name = &quot;bootenv01key&quot;;
        value = &quot;SOME VALUE&quot;;
});
</pre>
<p>In the example above, bootenv01key is not overwritten by a value in uEnv.txt because the flag &quot;nooverride&quot; is set.</p> <h3>eMMC handler</h3>
<p>This is a script handler used to manage the eMMC boot partitions.</p>
<p>The <b>emmc_boot</b> selects the eMMC hardware boot partition based on the device name. The number following <b>boot</b> in the device path is used to determine the boot partition to be selected:</p> <ul> <li><b>/dev/mmcblkXboot0</b> selects boot partition 0</li> <li><b>/dev/mmcblkXboot1</b> selects boot partition 1</li>
</ul><p>The <b>emmc_boot_toggle</b> toggles the active eMMC hardware boot partition for the specified device.</p>
<p>Example selecting boot partition 1:</p> 
<pre>scripts: (
{
   type = &quot;emmc_boot&quot;;
   device = &quot;/dev/mmcblk1boot1&quot;;
}
</pre>
<p>Example toggling the active boot partition:</p> 
<pre>scripts: (
{
   type = &quot;emmc_boot_toggle&quot;;
   device = &quot;/dev/mmcblk1&quot;;
}
</pre>
<h3>Archive handler</h3>
<p>The archive handler extracts an archive to a destination path. It supports whatever format libarchive has been compiled to support, for example even if SWUpdate itself has no direct support for xz it can be possible to extract tar.xz files with it.</p>
<p>The attribute <i>preserve-attributes</i> must be set to preserve timestamps. uid/gid (numeric) and extended attributes. File modes (such as chmod 0755/0600) are always preserved.</p>
<p>The property <i>create-destination</i> can be set to the string <i>true</i> to have SWUpdate create the destination path before extraction.</p> 
<pre>files: (
        {
                filename = &quot;examples.tar.zst&quot;;
                type = &quot;archive&quot;;
                path = &quot;/extract/here&quot;;
                preserve-attributes = true;
                installed-directly = true;
                properties: {
                        create-destination = &quot;true&quot;;
                }
        }
);
</pre>
<h3>Disk partitioner</h3>
<p>This handler creates or modifies partitions using the library libfdisk. Handler must be put into the <i>partitions</i> section of sw-description. Setup for each partition is put into the <i>properties</i> field of sw-description. After writing the partition table it may create a file system on selected partitions. (Available only if CONFIG_DISKFORMAT is set.)</p> <h3>Properties for diskpart handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">labeltype</td> <td style="border-right-style: solid;">string</td> <td>&quot;gpt&quot; or &quot;dos&quot;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nolock</td> <td style="border-right-style: solid;">string</td> <td>&quot;true&quot; or &quot;false&quot; (default=false) This is like a force. If it is set, a lock failure will be ignored(lock will still be attempted).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">noinuse</td> <td style="border-right-style: solid;">string</td> <td>&quot;true&quot; or &quot;false&quot; (default=false) If set, it does not require the device to be not in use (mounted, etc.)</td> </tr> <tr> <td style="border-right-style: solid;">partition-X</td> <td style="border-right-style: solid;">array</td> <td>Array of values belonging to the partition number X</td> </tr>
</table>
<p>For each partition, an array of couples key=value must be given. The following keys are supported:</p> <h3>Setup for a disk partition</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">size</td> <td style="border-right-style: solid;">string</td> <td>Size of partition. K, M and G can be used for Kilobytes, Megabytes and Gigabytes.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">start</td> <td style="border-right-style: solid;">integer</td> <td>First sector for the partition</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td style="border-right-style: solid;">string</td> <td>Name of the partition</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">type</td> <td style="border-right-style: solid;">string</td> <td>Type of partition, it has two different meanings. It is the hex code for DOS (MBR) partition table or it is the string identifier in case of GPT.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dostype</td> <td style="border-right-style: solid;">string</td> <td>Type of DOS (MBR) partition entry when using a table with a &quot;gpt&quot; labeltype. Using this option will create a hybrid MBR table. It is the hex code for DOS (MBR) partition table. This would typically be used when one wants to use a GPT formatted disk with a board that requires a dos table entry for initial bootstrapping. Note: A maximum of 3 partitions can have a dostype specified, this limit only applies to dos table entries and does not affect partitions without a dostype specified.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">fstype</td> <td style="border-right-style: solid;">string</td> <td>Optional filesystem type to be created on the partition. If no fstype key is given, no file will be created on the corresponding partition. vfat / ext2 / ext3 /ext4 / btrfs file system is supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">partuuid</td> <td style="border-right-style: solid;">string</td> <td>The partition UUID (GPT only). If omitted, a UUID will be generated automatically.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">flag</td> <td style="border-right-style: solid;">string</td> <td>The following flags are supported: Dos Partition : &quot;boot&quot; set bootflag</td> </tr> <tr> <td style="border-right-style: solid;">force</td> <td style="border-right-style: solid;">string</td> <td>If set to &quot;true&quot;, existing file-system shall be overwritten uncoditionally. Default value is &quot;false&quot;.</td> </tr>
</table>
<p>GPT example:</p> 
<pre>partitions: (
{
   type = &quot;diskpart&quot;;
   device = &quot;/dev/sde&quot;;
   properties: {
        labeltype = &quot;gpt&quot;;
        partition-1 = [ &quot;size=64M&quot;, &quot;start=2048&quot;,
            &quot;name=bigrootfs&quot;, &quot;type=C12A7328-F81F-11D2-BA4B-00A0C93EC93B&quot;];
        partition-2 = [&quot;size=256M&quot;, &quot;start=133120&quot;,
            &quot;name=ldata&quot;, &quot;type=EBD0A0A2-B9E5-4433-87C0-68B6B72699C7&quot;,
            &quot;fstype=vfat&quot;];
        partition-3 = [&quot;size=512M&quot;, &quot;start=657408&quot;,
            &quot;name=log&quot;, &quot;fstype =ext4&quot;, 63DAF-8483-4772-8E79-3D69D8477DE4&quot;];
        partition-4 = [&quot;size=4G&quot;, &quot;start=1705984&quot;,
            &quot;name=system&quot;,  &quot;type=0FC63DAF-8483-4772-8E79-3D69D8477DE4&quot;];
        partition-5 = [&quot;size=512M&quot;, &quot;start=10094592&quot;,
            &quot;name=part5&quot;,  &quot;type=0FC63DAF-8483-4772-8E79-3D69D8477DE4&quot;];
   }
}
</pre>
<p>MBR Example:</p> 
<pre>partitions: (
{
   type = &quot;diskpart&quot;;
   device = &quot;/dev/sde&quot;;
   properties: {
        labeltype = &quot;dos&quot;;
        partition-1 = [ &quot;size=64M&quot;, &quot;start=2048&quot;, &quot;name=bigrootfs&quot;, &quot;type=0x83&quot;];
        partition-2 = [&quot;size=256M&quot;, &quot;start=133120&quot;, &quot;name=ldata&quot;, &quot;type=0x83&quot;];
        partition-3 = [&quot;size=256M&quot;, &quot;start=657408&quot;, &quot;name=log&quot;, &quot;type=0x83&quot;];
        partition-4 = [&quot;size=6G&quot;, &quot;start=1181696&quot;, &quot;name=system&quot;,  &quot;type=0x5&quot;];
        partition-5 = [&quot;size=512M&quot;, &quot;start=1183744&quot;, &quot;name=part5&quot;,  &quot;type=0x83&quot;];
        partition-6 = [&quot;size=512M&quot;, &quot;start=2234368&quot;, &quot;name=part6&quot;,  &quot;type=0x83&quot;];
        partition-7 = [&quot;size=16M&quot;, &quot;start=3284992&quot;, &quot;name=part7&quot;, &quot;type=0x6&quot;,
            &quot;fstype=vfat&quot;];
   }
}
</pre>
<h3>Toggleboot Handler</h3>
<p>This handler is a script handler. It turns on the bootflag for one of a disk partition if the partition table is DOS. It reports an error if the table is GPT.</p> 
<pre>script: (
{
   type = &quot;toggleboot&quot;;
   device = &quot;/dev/sde&quot;;
   properties: {
        partition = &quot;1&quot;;
   }
}
</pre>
<h3>GPT Partition Handler</h3> <h3>GPT Partition Installer</h3>
<p>There is a handler gptpart that allows writing an image into a gpt partition selected by the name. This handler do not modify the gpt partition (type, size, ...), it just writes the image in the GPT partition.</p> 
<pre>images: (
        {
                filename = &quot;u-boot.bin&quot;;
                type = &quot;gptpart&quot;;
                device = &quot;/dev/vdb&quot;;
                volume = &quot;u-boot-1&quot;;
                offset = &quot;1024&quot;;
        },
        {
                filename = &quot;kernel.bin&quot;;
                type = &quot;gptpart&quot;;
                device = &quot;/dev/vdb&quot;;
                volume = &quot;kernel-1&quot;;
        },
);
</pre>
<h3>GPT Partition Swap</h3>
<p>There is a handler gptswap that allow to swap gpt partitions after all the images were flashed. This handler only swaps the name of the partition. It could be useful for a dual bank strategy. This handler is a script for the point of view of SWUpdate, so the node that provides it should be added in the section scripts.</p>
<p>Simple example:</p> 
<pre>scripts: (
        {
                type = &quot;gptswap&quot;;
                device = &quot;/dev/vdb&quot;;
                properties =
                {
                        swap-0 = [ &quot;u-boot-0&quot; , &quot;u-boot-1&quot; ];
                        swap-1 = [ &quot;kernel-0&quot; , &quot;kernel-1&quot; ];
                };
        },
);
</pre>
<h3>Diskformat Handler</h3>
<p>This handler checks if the device already has a file system of the specified type. (Available only if CONFIG_DISKFORMAT is set.) If the file system does not yet exist, it will be created. In case an existing file system shall be overwritten, this can be achieved by setting the property <b>force</b> to <b>true</b>.</p> 
<pre>partitions: (
{
        type = &quot;diskformat&quot;;
        device = &quot;/dev/loop0p1&quot;;
        properties: {
                fstype = &quot;vfat&quot;;
                force = &quot;true&quot;;
        }
})
</pre>
<h3>Unique UUID Handler</h3>
<p>This handler checks if the device already has a filesystems with a provide UUID. This is helpful in case the bootloader chooses the device to boot from the UUID and not from the partition number. One use case is with the GRUB bootloader when GRUB_DISABLE_LINUX_UUID is not set, as usual on Linux Distro as Debian or Ubuntu.</p>
<p>The handler iterates all UUIDs given in sw-description and raises error if one of them is found on the device. It is a partition handler and it runs before any image is installed.</p> 
<pre>partitions: (
{
        type = &quot;uniqueuuid&quot;;
        properties: {
                fs-uuid = [&quot;21f16cae-612f-4bc6-8ef5-e68cc9dc4380&quot;,
                           &quot;18e12df1-d8e1-4283-8727-37727eb4261d&quot;];
        }
});
</pre>
<h3>BTRFS Handler</h3> <h3>BTRFS Partition Handler</h3>
<p>This handler is activated if support for BTRFS is on. It allows to created and delete subvolumes during an update.</p> 
<pre>partitions: (
{
        type = &quot;btrfs&quot;;
        device = &quot;/dev/loop0p1&quot;;
        properties: {
                command = &lt; one of create&quot; or &quot;delete&quot; &gt;
                path = &lt;path for the subvolume&gt;;
                mount = &quot;true&quot; or missing;
                create-destination = &quot;true&quot; or missing;
        }
})
</pre>
<p>If <i>mount</i> is set, SWUpdate will mount the device and the path is appended to the mountpoint used with mount. If device is already mounted, path is the absolute path.</p> <h3>BTRFS Snapshot Handler</h3>
<p>The handler allows to install a BTRFS snapshot created with the &quot;btrfs send&quot; command. SWUpdate is using the external &quot;btrfs&quot; utility, that must be installed on the target, and &quot;btrfs receive&quot; is executed by sending the stream to the command.</p>
<p>All generic features are available, that means that an artifact can be streamed by using the &quot;installed-directly&quot; attribute.</p> 
<pre>images: (
{
        filename = &quot;btrfs-snapshot&quot;;
        type = &quot;btrfs-receive&quot;;
        device = &lt;optional, device with BTRFS fs, must be set if tomount is &quot;true&quot;&gt;;
        properties: {
                path = &lt;mandatory, path where to install subvolume&gt;;
                btrfs-cmd = &lt;optional, path to btrfs command&gt;;
                tomount = &lt;boolean, optional, &quot;true&quot; / &quot;false&quot; &gt;;
        }
})
</pre>
<p>If <i>tomount</i> is set, SWUpdate will temporary mount &quot;device&quot; as BTRFS filesystem and will try to install the snapshot to <i>path</i>. <i>btrfs-cmd</i> is optional, fallback is /usr/bin/btrfs.</p> <h3>Generic Executor Handler</h3>
<p>The BTRFS snapshot handler requires to stream an artifact after normal handling (decompression, decryption, etc.) to the external command &quot;btrfs&quot; without any temporary copy. The same infrastructure can be used to stream any artifact to any arbitrary external command that accepts the stream as stdin. This is done with the &quot;executor&quot; handler.</p> 
<pre>{
        filename = &quot;test&quot;;
        type = &quot;executor&quot;;
        properties: {
                cmd = &lt;mandatory, command to be executed in a pipe&gt;;
        }
}
</pre>
<p>If <i>create-destination</i> is set, SWUpdate will create the destination path of the subvolume before creating it.</p> <h3>Delta Update Handler</h3>
<p>The handler processes a ZCHUNK header and finds which chunks should be downloaded after generating the corresponding header of the running artifact to be updated. The handler uses just a couple of attributes from the main setup, and gets more information from the properties. The attributes are then passed to a secondary handler that will install the artifact after the delta handler has assembled it. The handler requires ZST because this is the compression format for Zchunk.</p>
<p>The SWU must just contain the ZCK's header, while the ZCK file is put as it is on the server. The utilities in Zchunk project are used to build the ZCK file.</p> 
<pre>zck -u -h sha256 &lt;artifact&gt;
</pre>
<p>This will generates a file &lt;arifact&gt;.zck. To extract the header, use the <i>zck_read_header</i> utility:</p> 
<pre>HSIZE=`zck_read_header -v &lt;artifact&gt;.zck | grep &quot;Header size&quot; | cut -d':' -f2`
dd if=&lt;artifact&gt;.zck of=&lt;artifact&gt;.header bs=1 count=$((HSIZE))
</pre>
<p>The resulting header file must be packed inside the SWU.</p> <h3>Properties for delta update handler</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">url</td> <td style="border-right-style: solid;">string</td> <td>This is the URL from where the handler will download the missing chunks. The server must support byte range header.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">source</td> <td style="border-right-style: solid;">string</td> <td>name of the device or file to be used for the comparison.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">chain</td> <td style="border-right-style: solid;">string</td> <td>this is the name (type) of the handler that is called after reassembling the artifact.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">zckfile</td> <td style="border-right-style: solid;">string</td> <td>name of the external ZCK file. This is used only if URL is not present or it is set to &quot;dynamic&quot;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">max-ranges</td> <td style="border-right-style: solid;">string</td> <td>Max number of ranges that a server can accept. Default value (150) should be ok for most servers.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">zckloglevel</td> <td style="border-right-style: solid;">string</td> <td>this sets the log level of the zcklib. Logs are intercepted by SWupdate and appear in SWUpdate's log. Value is one of debug,info warn,error,none</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">debug-chunks</td> <td style="border-right-style: solid;">string</td> <td>&quot;true&quot;, default is not set. This activates more verbose debugging output and the list of all chunks is printed, and it reports if a chunk is downloaded or copied from the source.</td> </tr> <tr> <td style="border-right-style: solid;">source-size</td> <td style="border-right-style: solid;">string</td> <td>This limits the index of the source It is helpful in case of filesystem in much bigger partition. It has the value for the size or it can be set to &quot;detect&quot; and the handler will try to find the effective size of fs.</td> </tr>
</table>
<p>Example:</p> 
<pre>{
        filename = &quot;software.header&quot;;
        type = &quot;delta&quot;;
        device = &quot;/dev/mmcblk0p2&quot;;
        properties: {
                url = &quot;http://examples.com/software.zck&quot;;
                chain = &quot;raw&quot;;
                source = &quot;/dev/mmcblk0p3&quot;;
                zckloglevel = &quot;error&quot;;
                /* debug-chunks = &quot;true&quot;; */
        };
}
</pre>
<p>It is not always possible to set the URL into sw-description. Hawkbit for example generates a URL when an artifact is uploaded, and URL is not available during build. The Hawkbit connector will send the URL to SWUpdate, that adds it to an own list. If the URL is not present as property, or it is set to &quot;dynamic&quot;, the handler asks the core for the URL for the &quot;zckfile&quot; property. Note that the URL is then not part of sw-description and for this reason not verified. Anyway, this is not a security issue, because all hashes related to the ZCK file are part of sw-description (as ZCK header), and each mismatch will stop the update.</p>
<p>The steps to use Delta Update are:</p> <h3>Hawkbit</h3> <ul> <li>create a distribution</li> <li>add a software module to the distribution</li> <li>in the &quot;Upload&quot;, adds both the SWU and the ZCK file. If you have multiple artifacts that will be installed as delta update, upload all required ZCK.</li>
</ul><h3>sw-description</h3>
<p>Use the <i>dynamic</i> keyword to set the URL in the properties. SWUpdate will then check if there is a URL for the value of <i>zckfile</i>. Value of zckfile must be set to the filename of the ZCK file uploaded to the Hawkbit server. Example:</p> 
<pre>images: (
      {
              filename = &quot;software.zck.header&quot;;
              type = &quot;delta&quot;;
              device = &quot;/dev/sde4&quot;;
              properties: {
                      url = &quot;dynamic&quot;;
                      chain = &quot;raw&quot;;
                      source = &quot;/dev/sde5&quot;;
                      zckloglevel = &quot;info&quot;;
                      source-size = &quot;detect&quot;;
                      zckfile = &quot;software.rootfs.ext4.zck&quot;;
              };
      }
</pre>
<p>Hawkbit has also some DOS countermeasures that should be deactivated, else Hawkbit thinks to be under attack and does not deliver the required chunks.</p>
<p>hawkbit.server.security.dos.filter.enabled=false hawkbit.server.security.dos.maxStatusEntriesPerAction=-1</p> <h3>Memory issue with zchunk</h3>
<p>SWUpdate will create the header from the current version, often from a block partition. As default, Zchunk creates a temporary file with all chunks in /tmp, that is at the end concatenated to the header and written to the destination file. This means that an amount of memory equal to the partition (SWUpdate does not compress the chunks) is required. This was solved with later version of Zchunk - check inside zchunk code if ZCK_NO_WRITE is supported.</p> <h3>Docker Handlers</h3>
<p>To improve containers update, a docker set of handlers implements part of the API to communicate with the docker daemon. Podman (another container solution) has a compatibility layer for docker REST API and could be used as well, but SWUpdate is currently not checking if a podman daemon must be started.</p>
<p>Goal of these handlers is just to provide the few API to update images and start containers - it does not implement the full API.</p> <h3>Docker Load Image</h3>
<p>This handler allow to load an image without copying temporarily and push it to the docker daemon. It implements the /images/load entry point., and it is implemented as &quot;image&quot; handler. The file should be in a format accepted by docker.</p> 
<pre>images: (
{
        filename = &quot;docker-image.tar&quot;
        type = &quot;docker_imageload&quot;;
        installed-directly = true;
});
</pre>
<p>The handler checks return value (JSON message) from the daemon, and returns with success if the image is added.</p>
<p>In case the file must be decompressed, SWUpdate requires the size of the decompressed image to be passed to the daemon:</p> 
<pre>images: (
{
        filename = &quot;alpine.tar.gz&quot;;
        type = &quot;docker_imageload&quot;;
        installed-directly = true;
        compressed = &quot;zlib&quot;;
        properties: {
             decompressed-size = &quot;5069312&quot;;
        };
});
</pre>
<h3>Docker Remove Image</h3>
<p>It is implemented as script (post install). Example:</p> 
<pre>scripts: ( {
        type = &quot;docker_imagedelete&quot;;
        properties: {
                name = &quot;alpine:3.4&quot;;
        };
});
</pre>
<h3>Docker Delete Unused Images</h3>
<p>It is implemented as script (post install). Example:</p> 
<pre>scripts: ( {
        type = &quot;docker_imageprune&quot;;
});
</pre>
<h3>Docker: container create</h3>
<p>It is implemented as post-install script. The script itself is the json file passed to the daemon to configure and set the container. The container is just created, not started.</p>
<p>For example, having this hello-world.json file:</p> 
<pre>{
        &quot;Image&quot;: &quot;hello-world&quot;,
        &quot;HostConfig&quot;: {
                &quot;RestartPolicy&quot;: {
                        &quot;Name&quot;: &quot;always&quot;
                },
        &quot;AutoRemove&quot;: false
        }
}
</pre>
<p>Creating the container can be done in sw-description with:</p> 
<pre>scripts: ( {
        filename = &quot;hello-world.json&quot;;
        type = &quot;docker_containercreate&quot;;
        properties: {
                name = &quot;helloworld&quot;; /* Name of container */
        }
});
</pre>
<h3>Docker Remove Container</h3>
<p>It is implemented as script (post install). Example:</p> 
<pre>scripts: ( {
        type = &quot;docker_containerdelete&quot;;
        properties: {
                name = &quot;helloworld&quot;;
        };
});
</pre>
<h3>Docker : Start / Stop containers</h3>
<p>Examples:</p> 
<pre>scripts: ( {
        type = &quot;docker_containerstart&quot;;
        properties: {
                name = &quot;helloworld&quot;;
        };
});
</pre>

<pre>scripts: ( {
        type = &quot;docker_containerstop&quot;;
        properties: {
                name = &quot;helloworld&quot;;
        };
});
</pre>
<h2>MONGOOSE DAEMON MODE</h2> <h3>Introduction</h3>
<p>Mongoose is a daemon mode of SWUpdate that provides a web server, web interface and web application.</p>
<p>The web application in <b>web-app</b> uses the Node.js &lt;https://nodejs.org/en/&gt; package manager and gulp &lt;https://gulpjs.com/&gt; as build tool. It depends on Bootstrap 4 &lt;https://getbootstrap.com/&gt;, Font Awesome 5 &lt;https://fontawesome.com/&gt; and Dropzone.js &lt;http://www.dropzonejs.com/&gt;.</p> <h3>Startup</h3>
<p>After having configured and compiled SWUpdate with enabled mongoose web server:</p> 
<pre>./swupdate --help
</pre>
<p>lists the mandatory and optional arguments to be provided to mongoose. As an example,</p> 
<pre>./swupdate -l 5 -w '-r ./examples/www/v2 -p 8080' -p 'reboot'
</pre>
<p>runs SWUpdate in mongoose daemon mode with log-level <b>TRACE</b> and a web server at &lt;http://localhost:8080&gt;.</p> <h3>Example</h3>
<p>The ready to use example of the web application in the <b>examples/www/v2</b> directory uses a Public Domain <i>background.jpg</i> image from pixabay &lt;https://pixabay.com/de/leiterbahn-platine-technologie-3157431/&gt; with is released under the Creative Commons CC0 license. The used <i>favicon.png</i> and <i>logo.png</i> images are made from the SWUpdate logo and therefore subject to the GNU General Public License version 2. You must comply to this license or replace the images with your own files.</p> <h3>Customize</h3>
<p>You could customize the web application inside the <b>web-app</b> directory. Beside the replace of the <i>favicon.png</i>, <i>logo.png</i> and <i>background.jpg</i> images inside the <b>images</b> directory you could customize the Bootstrap colors and settings inside the <b>scss/bootstrap.scss</b> style sheet. The style sheet changes need a rebuild of the web application source code.</p> <h3>Develop</h3>
<p>The development requires Node.js version 18 or greater and a prebuilt SWUpdate project with enabled mongoose web server and web application interface version 2 support.</p> <dl> 
<dt>1.</dt> 
<dd>Enter the web application directory:</dd>
</dl> 
<pre>cd ./web-app
</pre>
<dl> 
<dt>2.</dt> 
<dd>Install the dependencies:</dd>
</dl> 
<pre>npm install
</pre>
<dl> 
<dt>3.</dt> 
<dd>Build the web application:</dd>
</dl> 
<pre>npm run build
</pre>
<dl> 
<dt>4.</dt> 
<dd>Start the web application:</dd>
</dl> 
<pre>../swupdate -w '-r ./dist -p 8080' -p 'echo reboot'
</pre>
<dl> 
<dt>5.</dt> 
<dd>Test the web application:</dd>
</dl> <p>&lt;http://localhost:8080/&gt;</p><dl> 
<dt>6.</dt> 
<dd>Pack the web application (optional):</dd>
</dl> 
<pre>npm run package -- --output swupdate-www.tar.gz
</pre>
<h3>Contribute</h3>
<p>Please run the linter before any commit</p> 
<pre>npm run lint
</pre>
<h2>SURICATTA DAEMON MODE</h2> <h3>Introduction</h3>
<p>Suricatta is -- like mongoose -- a daemon mode of SWUpdate, hence the name suricatta (engl. meerkat) as it belongs to the mongoose family.</p>
<p>Suricatta regularly polls a remote server for updates, downloads, and installs them. Thereafter, it reboots the system and reports the update status to the server, based on an update state variable currently stored in bootloader's environment ensuring persistent storage across reboots. Some U-Boot script logics or U-Boot's <b>bootcount</b> feature may be utilized to alter this update state variable, e.g., by setting it to reflect failure in case booting the newly flashed root file system has failed and a switchback had to be performed.</p>
<p>Suricatta is designed to be extensible in terms of the servers supported as described in Section The Suricatta Interface. Currently, support for the hawkBit &lt;https://projects.eclipse.org/projects/iot.hawkbit&gt; server is implemented via the hawkBit Direct Device Integration API &lt;http://sp.apps.bosch-iot-cloud.com/documentation/developerguide/apispecifications/directdeviceintegrationapi.html&gt; alongside a simple general purpose HTTP server. The support for suricatta modules written in Lua is not a particular server support implementation but rather an option for writing such in Lua instead of C.</p> <h3>Running suricatta</h3>
<p>After having configured and compiled SWUpdate with enabled suricatta support for hawkBit,</p> 
<pre>./swupdate --help
</pre>
<p>lists the mandatory and optional arguments to be provided to suricatta when using hawkBit as server. As an example,</p> 
<pre>./swupdate -l 5 -u '-t default -u http://10.0.0.2:8080 -i 25'
</pre>
<p>runs SWUpdate in suricatta daemon mode with log-level <b>TRACE</b>, polling a hawkBit instance at <b>http://10.0.0.2:8080</b> with tenant <b>default</b> and device ID <b>25</b>.</p>
<p>If multiple server support is compiled in, the <b>-S</b> / <b>--server</b> option or a <b>server</b> entry in the configuration file's <b>[suricatta]</b> section selects the one to use at run-time. For convenience, when having support for just one server compiled-in, this is chosen automatically.</p>
<p>Note that on startup when having installed an update, suricatta tries to report the update status to its upstream server, e.g., hawkBit, prior to entering the main loop awaiting further updates. If this initial report fails, e.g., because of a not (yet) configured network or a currently unavailable hawkBit server, SWUpdate may exit with an according error code. This behavior allows one to, for example, try several upstream servers sequentially. If suricatta should keep retrying until the update status is reported to its upstream server irrespective of the error conditions, this has to be realized externally in terms of restarting SWUpdate on exit.</p>
<p>After an update has been performed, an agent listening on the progress interface may execute post-update actions, e.g., a reboot, on receiving <b>DONE</b>. Additionally, a post-update command specified in the configuration file or given by the <b>-p</b> command line option can be executed.</p>
<p>Note that at least a restart of SWUpdate has to be performed as post-update action since only then suricatta tries to report the update status to its upstream server. Otherwise, succinct update actions announced by the upstream server are skipped with an according message until a restart of SWUpdate has happened in order to not install the same update again.</p> <h3>The Suricatta Interface</h3>
<p>Support for servers other than hawkBit or the general purpose HTTP server can be realized by implementing the &quot;interfaces&quot; described in <b>include/channel.h</b> and <b>include/suricatta/server.h</b>, the latter either in C or in Lua. The channel interface abstracts a particular connection to the server, e.g., HTTP-based in case of hawkBit. The server interface defines the logics to poll and install updates. See <b>corelib/channel_curl.c</b> / <b>include/channel_curl.h</b> and <b>suricatta/server_hawkbit.{c,h}</b> for an example implementation in C targeted towards hawkBit.</p>
<p><b>include/channel.h</b> describes the functionality a channel has to implement:</p> 
<pre>typedef struct channel channel_t;
struct channel {
    ...
};
channel_t *channel_new(void);
</pre>
<p>which sets up and returns a <b>channel_t</b> struct with pointers to functions for opening, closing, fetching, and sending data over the channel.</p>
<p><b>include/suricatta/server.h</b> describes the functionality a server has to implement:</p> 
<pre>typedef struct {
    server_op_res_t has_pending_action(int *action_id);
    server_op_res_t install_update(void);
    server_op_res_t send_target_data(void);
    unsigned int get_polling_interval(void);
    server_op_res_t start(const char *cfgfname, int argc, char *argv[]);
    server_op_res_t stop(void);
    server_op_res_t ipc(int fd);
    void (*help)(void);
} server_t;
</pre>
<p>These functions constituting a particular suricatta server implementation have to be registered for being selectable at run-time by calling <b>register_server()</b> (see <b>include/suricatta/server.h</b>) with a name and a <b>server_t</b> struct pointer implemented in a <b>__attribute__((constructor))</b> marked function, see <b>suricatta/server_hawkbit.c</b> as example.</p>
<p>The type <b>server_op_res_t</b> is defined in <b>include/suricatta/suricatta.h</b>. It represents the valid function return codes for a server's implementation.</p>
<p>In addition to implementing the particular channel and server, the <b>suricatta/Kconfig</b> file has to be adapted to include a new option so that the new implementation becomes selectable in SWUpdate's configuration. In the simplest case, adding an option like the following one for hawkBit into the <b>menu &quot;Server&quot;</b> section is sufficient.</p> 
<pre>config SURICATTA_HAWKBIT
    bool &quot;hawkBit support&quot;
    default y
    select JSON
    help
      Support for hawkBit server.
      https://projects.eclipse.org/projects/iot.hawkbit
</pre>
<p>Having included the new server implementation into the configuration, edit <b>suricatta/Makefile</b> to specify the implementation's linkage into the SWUpdate binary, e.g., for the hawkBit example implementation, the following lines add <b>server_hawkbit.o</b> to the resulting SWUpdate binary if <b>SURICATTA_HAWKBIT</b> was selected while configuring SWUpdate.</p> 
<pre>ifneq ($(CONFIG_SURICATTA_HAWKBIT),)
obj-$(CONFIG_SURICATTA) += server_hawkbit.o
endif
</pre>
<h3>Support for wfx</h3>
<p>The wfx &lt;https://github.com/siemens/wfx&gt; server is supported by the Lua Suricatta module <b>suricatta/server_wfx.lua</b> (cf. Section Support for Suricatta Modules in Lua). Specifically, it implements a binding to the Device Artifact Update &lt;https://github.com/siemens/wfx/tree/main/workflow/dau&gt; (DAU) workflow family.</p>
<p>If enabled via <b>CONFIG_SURICATTA_WFX</b>, the wfx Lua Suricatta module is embedded into the SWUpdate binary so that no extra deployment steps are required. Note that this is purely a convenience shortcut for the installation of a Lua Suricatta module as described in Support for Suricatta Modules in Lua.</p> <h3>Job Definition</h3>
<p>As being a general purpose workflow executor, wfx doesn't impose a particular job definition nor schema, except that it's in JSON format. Instead, the job definition is a contract between the operator creating jobs, each possibly following a different workflow, and the client(s) executing those jobs in lock-step with the wfx.</p>
<p>The wfx Lua Suricatta module understands job definitions as in the following example (see <b>job.definition.json_schema</b> in <b>suricatta/server_wfx.lua</b>):</p> 
<pre>{
    &quot;version&quot;: &quot;1.0&quot;,
    &quot;type&quot;: [&quot;firmware&quot;, &quot;dummy&quot;],
    &quot;artifacts&quot;: [
        {
            &quot;name&quot;: &quot;Example Device Firmware Artifact&quot;,
            &quot;version&quot;: &quot;1.1&quot;,
            &quot;uri&quot;: &quot;http://localhost:8080/download/example_artifact.swu&quot;
        }
    ]
}
</pre>
<p>The <b>type</b> list field allows to label update jobs. Labels are sent <b>:</b>-concatenated to the progress interface on Update Activation. The only predefined label <b>firmware</b> instructs the wfx Lua Suricatta module to record an installed update to the bootloader environment (see Bootloader Interface). Within the artifacts list, only the <b>uri</b> field is strictly required for each artifact while the fields <b>name</b> and <b>version</b> are used for informational purposes, if provided. Further fields, including top-level fields, are ignored on purpose and may be freely used, e.g., to enrich the job definition with metadata for update management.</p>
<p>Since wfx is not concerned with the job definition except for conveying it to the client (i.e. SWUpdate), it can be adapted to specific needs by feeding a different job definition into the wfx on job creation and adapting the verification and job handling methods in the wfx Lua Suricatta module's <b>job.definition = {...}</b> Table.</p> <h3>Workflows</h3>
<p>The two Device Artifact Update (DAU) workflows wfx.workflow.dau.direct &lt;https://github.com/siemens/wfx/blob/main/workflow/dau/wfx.workflow.dau.direct.yml&gt; and wfx.workflow.dau.phased &lt;https://github.com/siemens/wfx/blob/main/workflow/dau/wfx.workflow.dau.phased.yml&gt; are supported by the wfx Lua Suricatta module. Hint: Use wfx's <b>wfx-viewer</b> command line tool to visualize the YAML workflows in SVG or PlantUML format.</p>
<p>For each transition in a workflow for which the <b>eligible</b> field contains <b>CLIENT</b>, e.g.,</p> 
<pre>transitions:
  - from: &lt;FROM_STATE&gt;
    to: &lt;TO_STATE&gt;
    eligible: CLIENT
</pre>
<p>there has to be a matching transition execution function defined in the wfx Lua Suricatta module. It executes the client actions to go from state <b>&lt;FROM_STATE&gt;</b> to state <b>&lt;TO_STATE&gt;</b> and finally sends the new job status to the wfx, updating it:</p> 
<pre>job.workflow.dispatch:set(
    &quot;&lt;FROM_STATE&gt;&quot;,
    &quot;&lt;TO_STATE&gt;&quot;,
    --- @param  self  job.workflow.transition
    --- @param  job   job
    --- @return transition.result
    function(self, job)
        if not job.status
            :set({
                state = self.to.name, -- resolves to `&lt;TO_STATE&gt;`
                message = (&quot;[%s] &lt;TO_STATE&gt; reached&quot;):format(self.to.name),
                progress = 100,
            })
            :send() then
            -- Do not try to execute further transitions, yield to wfx.
            return transition.result.FAIL_YIELD
        end
        return transition.result.COMPLETED
    end
)
</pre>
<p>See <b>suricatta/server_wfx.lua</b> for examples of such transition execution functions.</p>
<p>New or adapted workflows are supported by appropriately defining/modifying the transition execution functions in <b>suricatta/server_wfx.lua</b> -- or taking it as inspiration and creating a new wfx Lua Suricatta module as described in Support for Suricatta Modules in Lua.</p> <h3>Update Activation</h3>
<p>The Device Artifact Update (DAU) workflows offer a dedicated activation step in the update steps sequence to decouple artifact installation and activation times so to not, e.g., upon a power-cut, prematurely test-boot into the new firmware after installation until the activation is actually due.</p>
<p>When the activation step is executed, the wfx Lua Suricatta module sends a progress message (see Getting information on running update) upon which a progress client executes or schedules activation measures. For example, the following JSON is sent as the progress message's <b>.info</b> field on activation of the Job Definition example given above:</p> 
<pre>{
    &quot;state&quot;: &quot;ACTIVATING&quot;,
    &quot;progress&quot;: 100,
    &quot;message&quot;: &quot;firmware:dummy&quot;
}
</pre>
<p>The progress message's <b>.status</b> is <b>PROGRESS</b>, see <b>tools/swupdate-progress.c</b> for details on how a progress client can be implemented.</p>
<p><b>Note:</b> The activation message may be sent multiple times if the update activation is pending, namely on each wfx poll operation and if a new update job is enqueued while the current one is not activated.</p>
<p>Because of the (predefined) <b>firmware</b> label present, the progress client should initiate or schedule a reboot of the device in order to test-boot the new firmware. Also because of the <b>firmware</b> label present, the wfx Lua Suricatta module records the installed update to the bootloader environment. If this label was missing, no such recording would've been made which is suitable for, e.g., configuration or application updates.</p>
<p>In order for the this mechanism to work, SWUpdate must not record the update to the bootloader environment after it has installed it or, in case of configuration or application updates, must not touch the bootloader environment at all (see the Sections <i>Update Transaction and Status Marker</i> and <i>bootloader</i> in SWUpdate: syntax and tags with the default parser).</p>
<p>Hence, for firmware updates requiring a test-boot into the new firmware, the following properties should be set in the <b>.swu</b> file's <b>sw-description</b>:</p> 
<pre>software =
{
    bootloader_transaction_marker = true;
    bootloader_state_marker = false;
    ...
</pre>
<p>For configuration or application updates, the following properties apply:</p> 
<pre>software =
{
    bootloader_transaction_marker = false;
    bootloader_state_marker = false;
    ...
</pre>
<h3>Support for general purpose HTTP server</h3>
<p>This is a very simple backend that uses standard HTTP response codes to signal if an update is available. There are closed source backends implementing this interface, but because the interface is very simple interface, this server type is also suitable for implementing an own backend server. For inspiration, there's a simple (mock) server implementation available in <b>examples/suricatta/server_general.py</b>.</p>
<p>The API consists of a GET with Query parameters to inform the server about the installed version. The query string has the format:</p> 
<pre>http(s)://&lt;base URL&gt;?param1=val1&amp;param2=value2...
</pre>
<p>As examples for parameters, the device can send its serial number, MAC address and the running version of the software. It is duty of the backend to interpret this - SWUpdate just takes them from the &quot;identify&quot; section of the configuration file and encodes the URL.</p>
<p>The server answers with the following return codes:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">HTTP Code</td> <td style="border-right-style: solid;">Text</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">302</td> <td style="border-right-style: solid;">Found</td> <td>A new software is available at URL in the Location header</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">400</td> <td style="border-right-style: solid;">Bad Request</td> <td>Some query parameters are missing or in wrong format</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">403</td> <td style="border-right-style: solid;">Forbidden</td> <td>Client certificate not valid</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">404</td> <td style="border-right-style: solid;">Not found</td> <td>No update is available for this device</td> </tr> <tr> <td style="border-right-style: solid;">503</td> <td style="border-right-style: solid;">Unavailable</td> <td>An update is available but server can't handle another update process now.</td> </tr>
</table>
<p>Server's answer can contain the following headers:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Header's name</td> <td style="border-right-style: solid;">Codes</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Retry-after</td> <td style="border-right-style: solid;">503</td> <td>Contains a number which tells the device how long to wait until ask the next time for updates. (Seconds)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Content-MD5</td> <td style="border-right-style: solid;">302</td> <td>Contains the checksum of the update file which is available under the url of location header</td> </tr> <tr> <td style="border-right-style: solid;">Location</td> <td style="border-right-style: solid;">302</td> <td>URL where the update file can be downloaded.</td> </tr>
</table>
<p>The device can send logging data to the server. Any information is transmitted in a HTTP PUT request with the data as plain string in the message body. The Content-Type Header need to be set to text/plain.</p>
<p>The URL for the logging can be set as separate URL in the configuration file or via --logurl command line parameter:</p>
<p>The device sends data in a CSV format (Comma Separated Values). The format is:</p> 
<pre>value1,value2,...
</pre>
<p>The format can be specified in the configuration file. A <i>format</i> For each <i>event</i> can be set. The supported events are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Event</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">check</td> <td>dummy. It could send an event each time the server is polled.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">started</td> <td>A new software is found and SWUpdate starts to install it</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">success</td> <td>A new software was successfully installed</td> </tr> <tr> <td style="border-right-style: solid;">fail</td> <td>Failure by installing the new software</td> </tr>
</table>
<p>The <i>general server</i> has its own section inside the configuration file. All channel-specific options (SSL, proxy, rate limiting, and custom headers) are supported. As an example:</p> 
<pre>gservice =
{
        url             = ....;
        logurl          = ;
        polldelay       = 30;
        nocheckcert     = false;
        retry           = 3;
        retrywait       = 10;
        max-download-speed = &quot;512k&quot;;
        /*
        cafile          = &quot;/etc/ssl/cafile&quot;;
        sslkey          = &quot;/etc/ssl/sslkey&quot;;
        sslcert         = &quot;/etc/ssl/sslcert&quot;;
        */
        logevent : (
                {event = &quot;check&quot;; format=&quot;#2,date,fw,hw,sp&quot;},
                {event = &quot;started&quot;; format=&quot;#12,date,fw,hw,sp&quot;},
                {event = &quot;success&quot;; format=&quot;#13,date,fw,hw,sp&quot;},
                {event = &quot;fail&quot;; format=&quot;#14,date,fw,hw,sp&quot;}
        );
}
</pre>
<p>The available configuration options for the <b>gservice</b> section are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Type</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>url</b></td> <td style="border-right-style: solid;">string</td> <td>URL of the general suricatta server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>logurl</b></td> <td style="border-right-style: solid;">string</td> <td>URL where log/progress events are sent (via PUT).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>polldelay</b></td> <td style="border-right-style: solid;">integer</td> <td>Polling cycle in seconds.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>retry</b></td> <td style="border-right-style: solid;">integer</td> <td>Number of retries to connect to the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>retrywait</b></td> <td style="border-right-style: solid;">integer</td> <td>Time in seconds to wait between connection retries.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nocheckcert</b></td> <td style="border-right-style: solid;">boolean</td> <td>Skip SSL certificate validation if set to true.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>cafile</b></td> <td style="border-right-style: solid;">string</td> <td>Path to the Certificate Authority (PEM) bundle file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sslkey</b></td> <td style="border-right-style: solid;">string</td> <td>Path of the private key file for SSL connection.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sslcert</b></td> <td style="border-right-style: solid;">string</td> <td>Path of the certificate file for SSL connection.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sslkeypassword</b></td> <td style="border-right-style: solid;">string</td> <td>Password for the SSL private key.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ciphers</b></td> <td style="border-right-style: solid;">string</td> <td>Allowed ciphers suite list in CURL format.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>proxy</b></td> <td style="border-right-style: solid;">string</td> <td>HTTP proxy address to reach the server.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>interface</b></td> <td style="border-right-style: solid;">string</td> <td>Network interface or IP address to bind communication to.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>max-download-speed</b></td> <td style="border-right-style: solid;">string</td> <td>Maximum download speed limit (e.g., &quot;512k&quot;, &quot;1M&quot;).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>api_key_header</b></td> <td style="border-right-style: solid;">string</td> <td>HTTP custom header name used for API Key authentication.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>api_key</b></td> <td style="border-right-style: solid;">string</td> <td>Custom API Key authentication value.</td> </tr> <tr> <td style="border-right-style: solid;"><b>logevent</b></td> <td style="border-right-style: solid;">array</td> <td>Array of tables for defining event reporting formats.</td> </tr>
</table>
<p><i>date</i> is a special field and it is interpreted as localtime in RFC 2822 format. Each Comma Separated field is looked up inside the <i>identify</i> section in the configuration file, and if a match is found the substitution occurs. In case of no match, the field is sent as it is. For example, if the identify section has the following values:</p> 
<pre>identify : (
        { name = &quot;sp&quot;; value = &quot;333&quot;; },
        { name = &quot;hw&quot;; value = &quot;ipse&quot;; },
        { name = &quot;fw&quot;; value = &quot;1.0&quot;; }
);
</pre>
<p>with the events set as above, the formatted text in case of &quot;success&quot; will be:</p> 
<pre>Formatted log: #13,Mon, 17 Sep 2018 10:55:18 CEST,1.0,ipse,333
</pre>
<h3>Support for Suricatta Modules in Lua</h3>
<p>The <b>server_lua.c</b> C-to-Lua bridge enables writing suricatta modules in Lua. It provides the infrastructure in terms of the interface to SWUpdate &quot;core&quot; to the Lua realm, enabling the &quot;business logic&quot; such as handling update flows and communicating with backend server APIs to be modeled in Lua. To the Lua realm, the <b>server_lua.c</b> C-to-Lua bridge provides the same functionality as the other suricatta modules written in C have, realizing a separation of means and control. Effectively, it lifts the interface outlined in Section The Suricatta Interface to the Lua realm.</p>
<p>As an example server implementation, see <b>examples/suricatta/server_general.py</b> for a simple (mock) server of a backend that's modeled after the &quot;General Purpose HTTP Server&quot; (cf. Section Support for general purpose HTTP server). The matching Lua suricatta module is found in <b>examples/suricatta/swupdate_suricatta.lua</b>. Place it in Lua's path so that a <b>require(&quot;swupdate_suricatta&quot;)</b> can load it or embed it into the SWUpdate binary by enabling <b>CONFIG_EMBEDDED_SURICATTA_LUA</b> and setting <b>CONFIG_EMBEDDED_SURICATTA_LUA_SOURCE</b> accordingly.</p>
<p>The interface specification in terms of a Lua (suricatta) module is found in <b>suricatta/suricatta.lua</b>, reproduced for convenience in Section Lua Suricatta Interface Specification.</p> <h3><i>suricatta</i></h3>
<p>The <b>suricatta</b> table is the module's main table housing the exposed functions and definitions via the sub-tables described below. In addition, the main functions <b>suricatta.install()</b> and <b>suricatta.download()</b> as well as the convenience functions <b>suricatta.getversion()</b>, <b>suricatta.sleep()</b>, and <b>suricatta.get_tmpdir()</b> are exposed:</p>
<p>The function <b>suricatta.install(install_channel)</b> installs an update artifact from a remote server or a local file. The <b>install_channel</b> table parameter designates the channel to be used for accessing the artifact plus channel options diverging from the defaults set at channel creation time. For example, an <b>install_channel</b> table may look like this:</p> 
<pre>{ channel = chn, url = &quot;https://artifacts.io/update.swu&quot; }
</pre>
<p>where <b>chn</b> is the return value of a call to <b>channel.open()</b>. The other table attributes, like <b>url</b> in this example, are channel options diverging from or omitted while channel creation time, see suricatta.channel. For installing a local file, an <b>install_channel</b> table may look like this:</p> 
<pre>{ channel = chn, url = &quot;file:///path/to/file.swu&quot; }
</pre>
<p>The function <b>suricatta.download(download_channel, localpath)</b> just downloads an update artifact. The parameter <b>download_channel</b> is as for <b>suricatta.install()</b>. The parameter <b>localpath</b> designates the output path for the artifact. The <b>suricatta.get_tmpdir()</b> function (see below) is in particular useful for this case to supply a temporary download location as <b>localpath</b>. A just downloaded artifact may be installed later using <b>suricata.install()</b> with an appropriate <b>file://</b> URL, realizing a deferred installation.</p>
<p>Both, <b>suricatta.install()</b> and <b>suricatta.download()</b> return <b>true</b>, or, in case of error, <b>nil</b>, a <b>suricatta.status</b> value, and a table with messages in case of errors, else an empty table.</p>

<p>The function <b>suricatta.getversion()</b> returns a table with SWUpdate's <b>version</b> and <b>patchlevel</b> fields. This information can be used to determine API (in-)compatibility of the Lua suricatta module with the SWUpdate version running it.</p>
<p>The function <b>suricatta.sleep(seconds)</b> is a wrapper around <i><a href="/docs/linux/man/3-sleep/">SLEEP</a>(3)</i> for, e.g., implementing a REST API call retry mechanism after a number of given seconds have elapsed.</p>
<p>The function <b>suricatta.get_tmpdir()</b> returns the path to SWUpdate's temporary working directory where, e.g., the <b>suricatta.download()</b> function may place the downloaded artifacts.</p> <h3><i>suricatta.status</i></h3>
<p>The <b>suricatta.status</b> table exposes the <b>server_op_res_t</b> enum values defined in <b>include/util.h</b> to the Lua realm.</p> <h3><i>suricatta.notify</i></h3>
<p>The <b>suricatta.notify</b> table provides the usual logging functions to the Lua suricatta module matching their uppercase-named pendants available in the C realm.</p>
<p>One notable exception is <b>suricatta.notify.progress(message, cause)</b> which dispatches the message to the progress interface (see Getting information on running update). Custom progress client implementations listening and acting on custom progress messages can be realized using this function.</p>
<p>All notify functions return <b>nil</b>.</p> <h3><i>suricatta.pstate</i></h3>
<p>The <b>suricatta.pstate</b> table provides a binding to SWUpdate's (persistent) state handling functions defined in <b>include/state.h</b>, however, limited to the bootloader environment variable <b>STATE_KEY</b> defined by <b>CONFIG_UPDATE_STATE_BOOTLOADER</b> and defaulting to <b>ustate</b>. In addition, it captures the <b>update_state_t</b> enum values.</p>
<p>The function <b>suricatta.pstate.save(state)</b> requires one of <b>suricatta.pstate</b>'s &quot;enum&quot; values as parameter and returns <b>true</b>, or, in case of error, <b>nil</b>. The function <b>suricatta.pstate.get()</b> returns one of <b>suricatta.pstate</b>'s &quot;enum&quot; values or, in case of error, <b>STATE_ERROR</b>.</p> <h3><i>suricatta.server</i></h3>
<p>The <b>suricatta.server</b> table provides the sole function <b>suricatta.server.register(function_p, purpose)</b>. It registers a Lua function &quot;pointed&quot; to by <b>function_p</b> for the purpose <b>purpose</b> which is defined by <b>suricatta.server</b>'s &quot;enum&quot; values. Those enum values correspond to the functions defined in the interface outlined in the Section on The Suricatta Interface.</p>
<p>In addition to these functions, the two callback functions <b>CALLBACK_PROGRESS</b> and <b>CALLBACK_CHECK_CANCEL</b> can be registered optionally: The former can be used to upload progress information to the server while the latter serves as <b>dwlwrdata</b> function (see <b>include/channel_curl.h</b>) to decide on whether an installation should be aborted while the download phase.</p>
<p>For details on the (callback) functions and their signatures, see the interface specification <b>suricatta/suricatta.lua</b> and the documented example Lua suricatta module found in <b>examples/suricatta/swupdate_suricatta.lua</b>.</p>
<p>The <b>suricatta.server.register()</b> function returns <b>true</b>, or, in case of error, <b>nil</b>.</p> <h3><i>suricatta.channel</i></h3>
<p>The <b>suricatta.channel</b> table captures channel handling for suricatta Lua modules. The single function <b>suricatta.channel.open(options)</b> creates and opens a channel to a server. Its single parameter <b>options</b> is a table specifying the channel's default options such as <i>proxy</i>, <i>retries</i>, <i>usessl</i>, <i>strictssl</i>, or <i>headers_to_send</i>. For convenience, options that may change per request such as <i>url</i>, <i>content-type</i>, or <i>headers_to_send</i> may be set as defaults on channel creation time while being selectively overruled on a per request basis. The channel options currently supported to be set are listed in the <b>suricatta.channel.options</b> table. In essence, the <b>options</b> parameter table is the Lua table equivalent of <b>include/channel_curl.h</b>'s <b>channel_data_t</b>.</p>
<p>The <b>suricatta.channel.open(options)</b> function returns a channel table which is either passed to the <b>suricatta.install()</b> and <b>suricatta.download()</b> functions or used directly for communication with a server. More specifically, it has the three functions</p> <ul> <li><b>get(options)</b> for retrieving information from the server,</li> <li><b>put(options)</b> for sending information to the server, and</li> <li><b>close()</b> for closing the channel.</li>
</ul><p>The <b>get()</b> and <b>put()</b> functions' single parameter <b>options</b> is a per-request channel option table as described above.</p>
<p>The functions <b>get()</b> and <b>put()</b> return <b>true</b>, or, in case of error, <b>nil</b>, a <b>suricatta.status</b> value, and an operation result table. The latter contains the fields:</p> <ul> <li><b>http_response_code</b> carrying the HTTP error code,</li> <li><b>format</b> as one of <b>suricatta.channel.content</b>'s options,</li> <li><b>raw_reply</b> if <b>options</b> contained <b>format = suricatta.channel.content.RAW</b>,</li> <li><b>json_reply</b> if <b>options</b> contained <b>format = suricatta.channel.content.JSON</b>, and</li> <li>the HTTP headers received in the <b>received_headers</b> table, if any.</li>
</ul><p>The <b>suricatta.channel.content</b> &quot;enum&quot; table defines the &quot;format&quot;, i.e., the response body content type and whether to parse it or not:</p> <ul> <li><b>NONE</b> means the response body is discarded.</li> <li><b>RAW</b> means the raw server's reply is available as <b>raw_reply</b>.</li> <li><b>JSON</b> means the server's JSON reply is parsed into a Lua table and available as <b>json_reply</b>.</li>
</ul><p>The <b>suricatta.channel.method</b> &quot;enum&quot; table defines the HTTP method to use for a request issued with the <b>put(options)</b> function, i.e., <i>POST</i>, <i>PATCH</i>, or <i>PUT</i> as specified in the <b>options</b> parameter table via the <b>method</b> attribute. In addition to the HTTP method, the request body's content is set with the <b>request_body</b> attribute in the <b>options</b> parameter table.</p>
<p>As a contrived example, consider the following call to a channel's <b>put()</b> function</p> 
<pre>...
local res, _, data = channel.put({
        url          = string.format(&quot;%s/%s&quot;, base_url, device_id),
        content_type = &quot;application/json&quot;,
        method       = suricatta.channel.method.PATCH,
        format       = suricatta.channel.content.NONE,
        request_body = &quot;{ ... }&quot;
    })
...
</pre>
<p>that issues a HTTP <i>PATCH</i> to some URL with a JSON content without having interest in the response body.</p>
<p>More examples of how to use a channel can be found in the example suricatta Lua module <b>examples/suricatta/swupdate_suricatta.lua</b>.</p> <h3><i>suricatta.bootloader</i></h3>
<p>The <b>suricatta.bootloader</b> table exposes SWUpdate's bootloader environment modification functions to suricatta Lua modules.</p>
<p>The enum-like table <b>suricatta.bootloader.bootloaders</b> holds the bootloaders SWUpdate supports, i.e.</p> 
<pre>suricatta.bootloader.bootloaders = {
    EBG   = &quot;ebg&quot;,
    NONE  = &quot;none&quot;,
    GRUB  = &quot;grub&quot;,
    UBOOT = &quot;uboot&quot;,
},
</pre>
<p>The function <b>suricatta.bootloader.get()</b> returns the currently selected bootloader in terms of a <b>suricatta.bootloader.bootloaders</b> field value.</p>
<p>The function <b>suricatta.bootloader.is(name)</b> takes one of <b>suricatta.bootloader.bootloaders</b>'s field values as <b>name</b> and returns <b>true</b> if it is the currently selected bootloader, <b>false</b> otherwise.</p>
<p>The functions in the <b>suricatta.bootloader.env</b> table interact with the currently selected bootloader's environment:</p>
<p>The function <b>suricatta.bootloader.env.get(variable)</b> retrieves the value associated to <b>variable</b> from the bootloader's environment.</p>
<p>The function <b>suricatta.bootloader.env.set(variable, value)</b> sets the bootloader environment's key <b>variable</b> to <b>value</b>.</p>
<p>The function <b>suricatta.bootloader.env.unset(variable)</b> deletes the bootloader environment's key <b>variable</b>.</p>
<p>The function <b>suricatta.bootloader.env.apply(filename)</b> applies all key=value lines of a local file <b>filename</b> to the currently selected bootloader's environment.</p> <h3>Lua Suricatta Interface Specification</h3> 
<pre>--[[
    SWUpdate Suricatta Lua Module.
    Interface specification for the Lua module provided by the
    &quot;Suricatta Lua module&quot; suricatta &quot;server&quot; (suricatta/server_lua.c).
    Author: Christian Storm &lt;christian.storm@siemens.com&gt;
    Copyright (C) 2022, Siemens AG
    SPDX-License-Identifier: GPL-2.0-or-later
--]]
---@diagnostic disable: missing-return
---@diagnostic disable: unused-local
-- luacheck: no max line length
-- luacheck: no unused args
-- Note: Definitions prefixed with `---` are not part of the SWUpdate functionality
-- exposed to the Lua realm but instead are `typedef`-alikes returned by a function
-- of the SWUpdate Suricatta Lua Module. Nonetheless, they are in the suricatta
-- &quot;namespace&quot; for avoiding name clashes and, not least, convenience.
--- SWUpdate Suricatta Binding.
--
--- @class suricatta
local suricatta = {}
--- @enum suricatta.status
--- Lua equivalent of `server_op_res_t` enum as in `include/util.h`.
suricatta.status = {
    OK                  = 0,
    EERR                = 1,
    EBADMSG             = 2,
    EINIT               = 3,
    EACCES              = 4,
    EAGAIN              = 5,
    UPDATE_AVAILABLE    = 6,
    NO_UPDATE_AVAILABLE = 7,
    UPDATE_CANCELED     = 8,
    ID_REQUESTED        = 9,
}
--- SWUpdate notify function bindings.
--
-- Translates to `notify(string.format(message, ...))`,
-- @see `corelib/lua_interface.c`
-- except for `suricatta.notify.progress()`.
--
--- @class suricatta.notify
suricatta.notify = {
    --- @type fun(message: string, ...: any)
    error    = function(message, ...) end,
    --- @type fun(message: string, ...: any)
    trace    = function(message, ...) end,
    --- @type fun(message: string, ...: any)
    debug    = function(message, ...) end,
    --- @type fun(message: string, ...: any)
    info     = function(message, ...) end,
    --- @type fun(message: string, ...: any)
    warn     = function(message, ...) end,
    --- @type fun(message: string, cause:suricatta.ipc.progress_cause?)
    progress = function(message, cause) end,
}
--- SWUpdate's bootloader interface as in `include/bootloader.h`.
--
--- @class suricatta.bootloader
suricatta.bootloader = {
    --- @enum suricatta.bootloader.bootloaders
    --- Bootloaders supported by SWUpdate.
    bootloaders = {
        EBG   = &quot;ebg&quot;,
        NONE  = &quot;none&quot;,
        GRUB  = &quot;grub&quot;,
        UBOOT = &quot;uboot&quot;,
    },
}
--- Get currently set bootloader's name.
--
--- @return suricatta.bootloader.bootloaders | nil  # Name of currently set bootloader
suricatta.bootloader.get = function() end
--- Test whether bootloader `name` is currently set.
--
--- @param  name     suricatta.bootloader.bootloaders  Name of bootloader to test for being currently selected
--- @return boolean                                    # True if `name` is currently set bootloader, false otherwise
suricatta.bootloader.is = function(name) end
--- Operations on the currently set bootloader's environment.
--
--- @class suricatta.bootloader.env
suricatta.bootloader.env = {}
--- Get value of a bootloader environment variable.
--
--- @param  variable  string  Name of the bootloader environment variable to get value for
--- @return string | nil      # Value of the bootloader environment variable or nil if non-existent
suricatta.bootloader.env.get = function(variable) end
--- Set value of a bootloader environment variable.
--
--- @param  variable  string  Name of the bootloader environment variable to set
--- @param  value     string  Value to set the bootloader environment variable `variable` to
--- @return boolean | nil     # True on success, nil on error
suricatta.bootloader.env.set = function(variable, value) end
--- Drop a bootloader environment variable.
--
--- @param  variable  string  Name of the bootloader environment variable to drop
--- @return boolean | nil     # True on success, nil on error
suricatta.bootloader.env.unset = function(variable) end
--- Set multiple bootloader environment variables from local file.
--
--- @param  filename  string  Path to local file in format `&lt;variable&gt;=&lt;value&gt;`
--- @return boolean | nil     # True on success, nil on error
suricatta.bootloader.env.apply = function(filename) end
--- SWUpdate's persistent state IDs as in `include/state.h` and reverse-lookup.
--
--- @class suricatta.pstate
suricatta.pstate = {
    OK            = string.byte('0'), [string.byte('0')] = &quot;OK&quot;,
    INSTALLED     = string.byte('1'), [string.byte('1')] = &quot;INSTALLED&quot;,
    TESTING       = string.byte('2'), [string.byte('2')] = &quot;TESTING&quot;,
    FAILED        = string.byte('3'), [string.byte('3')] = &quot;FAILED&quot;,
    NOT_AVAILABLE = string.byte('4'), [string.byte('4')] = &quot;NOT_AVAILABLE&quot;,
    ERROR         = string.byte('5'), [string.byte('5')] = &quot;ERROR&quot;,
    WAIT          = string.byte('6'), [string.byte('6')] = &quot;WAIT&quot;,
    IN_PROGRESS   = string.byte('7'), [string.byte('7')] = &quot;IN_PROGRESS&quot;,
}
--- Get the current stored persistent state.
--
--- @return number   # Persistent state ID number, suricatta.pstate.ERROR if unsuccessful
suricatta.pstate.get = function() end
--- Save persistent state information.
--
--- @param  state  number  Persistent state ID number
--- @return boolean | nil  # True on success, nil on error
suricatta.pstate.save = function(state) end
--- Function registry IDs for Lua suricatta functions.
--
--- @class suricatta.server
suricatta.server = {
    HAS_PENDING_ACTION    = 0,
    INSTALL_UPDATE        = 1,
    SEND_TARGET_DATA      = 2,
    GET_POLLING_INTERVAL  = 3,
    SERVER_START          = 4,
    SERVER_STOP           = 5,
    IPC                   = 6,
    PRINT_HELP            = 7,
    CALLBACK_PROGRESS     = 8,
    CALLBACK_CHECK_CANCEL = 9,
}
--- Register a Lua function as Suricatta interface implementation.
--
--- @param  function_p  function   Function to register for `purpose`
--- @param  purpose     number     Suricatta interface function implemented (one of suricatta.server's enums)
--- @return boolean                # Whether operation was successful or not
suricatta.server.register = function(function_p, purpose) end
--- Channel result table.
--
-- Result in return of a channel operation.
--
--- @class suricatta.channel_operation_result
--- @field http_response_code  number
--- @field format              suricatta.channel.content
--- @field json_reply          table | nil   Table if `format` was `suricatta.channel.content.JSON`
--- @field raw_reply           string | nil  Table if `format` was `suricatta.channel.content.RAW`
--- @field received_headers    table&lt;string, string&gt; | nil
--- Options and methods on the opened channel.
--
-- Table as returned by `suricatta.channel.open()`.
--
--- @class suricatta.open_channel
--- @field options  suricatta.channel.options                                                                               Channel creation-time set options as in `include/channel_curl.h`.
--- @field get      fun(options: suricatta.channel.options): boolean, suricatta.status, suricatta.channel_operation_result  Channel get operation
--- @field put      fun(options: suricatta.channel.options): boolean, suricatta.status, suricatta.channel_operation_result  Channel put operation
--- @field close    fun()                                                                                                   Channel close operation
--- @class suricatta.channel
suricatta.channel = {
    -- Lua-alike of proxy environment variable usage marker as in `include/channel_curl.h`.
    -- An empty `proxy` string means to use proxy environment variables.
    -- @type string
    USE_PROXY_ENV = &quot;&quot;,
    --- @enum suricatta.channel.content
    --- Content type passed over the channel as in `include/channel_curl.h`.
    content = {
        NONE = 0,
        JSON = 1,
        RAW  = 2,
    },
    --- @enum suricatta.channel.method
    --- Transfer method to use over channel as in `include/channel_curl.h`.
    method = {
        GET   = 0,
        POST  = 1,
        PUT   = 2,
        PATCH = 3,
        DELETE = 4,
        HEAD  = 5,
    },
    --- Channel options as in `include/channel_curl.h`.
    --
    --- @class suricatta.channel.options
    --- @field url                 string | nil   `CURLOPT_URL` - URL for this transfer
    --- @field cached_file         string | nil   Resume download from cached file at path
    --- @field auth                string | nil   `CURLOPT_USERPWD` - user name and password to use in authentication
    --- @field request_body        string | nil   Data to send to server for `PUT` and `POST`
    --- @field iface               string | nil   `CURLOPT_INTERFACE` - source interface for outgoing traffic
    --- @field dry_run             boolean | nil  `swupdate_request`'s dry_run field as in `include/network_ipc.h`
    --- @field cafile              string | nil   `CURLOPT_CAINFO` - path to Certificate Authority (CA) bundle
    --- @field sslkey              string | nil   `CURLOPT_SSLKEY` - private key file for TLS and SSL client cert
    --- @field sslcert             string | nil   `CURLOPT_SSLCERT` - SSL client certificate
    --- @field ciphers             string | nil   `CURLOPT_SSL_CIPHER_LIST` - ciphers to use for TLS
    --- @field proxy               string | nil   `CURLOPT_PROXY` - proxy to use
    --- @field info                string | nil   `swupdate_request`'s info field as in `include/network_ipc.h`
    --- @field auth_token          string | nil   String appended to Header
    --- @field content_type        string | nil   `Content-Type:` and `Accept:` appended to Header
    --- @field retry_sleep         number | nil   Time to wait prior to retry and resume a download
    --- @field method              suricatta.channel.method | nil  Channel transfer method to use
    --- @field retries             number | nil   Maximal download attempt count
    --- @field low_speed_timeout   number | nil   `CURLOPT_LOW_SPEED_TIME` - low speed limit time period
    --- @field connection_timeout  number | nil   `CURLOPT_CONNECTTIMEOUT` - timeout for the connect phase
    --- @field format              suricatta.channel.content | nil  Content type passed over the channel
    --- @field debug               boolean | nil  Set channel debug logging
    --- @field usessl              boolean | nil  Enable SSL hash sum calculation
    --- @field strictssl           boolean | nil  `CURLOPT_SSL_VERIFYHOST` + `CURLOPT_SSL_VERIFYPEER`
    --- @field nocheckanswer       boolean | nil  Whether the reply is interpreted/logged and tried to be parsed
    --- @field nofollow            boolean | nil  `CURLOPT_FOLLOWLOCATION` - follow HTTP 3xx redirects
    --- @field max_download_speed  string | nil   `CURLOPT_MAX_RECV_SPEED_LARGE` - rate limit data download speed
    --- @field headers_to_send     table&lt;string, string&gt; | nil  Header to send
    options = {},
    --- Open a new channel.
    --
    --- @param  options  suricatta.channel.options  Channel default options overridable per operation
    --- @return boolean                             # Whether operation was successful or not
    --- @return suricatta.open_channel              # Options of and operations on the opened channel
    open = function(options) end,
}
--- Channel and Options Table to use for an operation.
--
-- Channel to use for the download / installation operation as returned by `suricatta.channel.open()`
-- plus channel options overriding the defaults per operation (@see suricatta.channel.options)
-- and specific options to the download / installation operation, e.g., `drain_messages`.
--
--- @class suricatta.operation_channel
--- @field channel          suricatta.open_channel           Channel table as returned by `suricatta.channel.open()`
--- @field drain_messages   boolean  | nil                   Whether to flush all progress messages or only those while in-flight operation (default)
--- @field                  suricatta.channel.options | nil  Channel options to override for this operation
--- Channel HTTP response table.
--
-- HTTP response information in return of a channel operation.
--
--- @class suricatta.channel_operation_response
--- @field http_response_code  number
--- @field received_headers    table&lt;string, string&gt;
--- Install an update artifact from remote server or local file.
--
-- If the protocol specified in Table `install_channel`'s `url` field is `file://`,
-- a local update artifact file is installed. If it is, e.g., `https://`, the
-- update artifact is downloaded *and* installed.
-- Note that this file is to be deleted, if applicable, from the Lua realm.
--
--- @see suricatta.download
--- @param  install_channel  suricatta.operation_channel  Channel to use for the download+installation operation
--- @return boolean                                       # Whether operation was successful or not
--- @return suricatta.status                              # Suricatta return code
--- @return table&lt;number, string&gt;                         # Error messages, if any
--- @return suricatta.channel_operation_response          # if `nocheckanswer` is not set, HTTP response information, if any
suricatta.install = function(install_channel) end
--- Download an update artifact from remote server.
--
-- `suricatta.download()` just downloads an update artifact from the remote server
-- without installing it. For later installation, call `suricatta.install()` with
-- an appropriate `install_channel` Table's `url` field.
--
--- @see suricatta.install
--- @param  download_channel  suricatta.operation_channel  Channel to use for the download operation
--- @param  localpath         string                       Path where to store the downloaded artifact to
--- @return boolean                                        # Whether operation was successful or not
--- @return suricatta.status                               # Suricatta return code
--- @return table&lt;number, string&gt;                          # Error messages, if any
--- @return suricatta.channel_operation_response           # if `nocheckanswer` is not set, HTTP response information, if any
suricatta.download = function(download_channel, localpath) end
--- Sleep for a number of seconds.
--
-- Call `SLEEP(3)` via C realm.
--
--- @param seconds number  # Number of seconds to sleep
suricatta.sleep = function(seconds) end
--- Get TMPDIR from SWUpdate.
--
-- @see `core/util.c` :: get_tmpdir()
--
--- @return string  # TMPDIR path
suricatta.get_tmpdir = function() end
--- SWUpdate version information.
--- @class suricatta.version
--- @field [1]         number  SWUpdate's version
--- @field [2]         number  SWUpdate's patch level
--- @field [3]         number  SWUpdate's sub level
--- @field version     number  SWUpdate's version
--- @field patchlevel  number  SWUpdate's patch level
--- @field sublevel    number  SWUpdate's sub level
--- Get SWUpdate version.
--
--- @return suricatta.version  # Table with `version` and `patchlevel` fields
suricatta.getversion = function() end
--- SWUpdate IPC types and definitions.
--
--- @class suricatta.ipc
suricatta.ipc = {}
--- @enum suricatta.ipc.sourcetype
--- Lua equivalent of `sourcetype` as in `include/swupdate_status.h`.
suricatta.ipc.sourcetype = {
    SOURCE_UNKNOWN           = 0,
    SOURCE_WEBSERVER         = 1,
    SOURCE_SURICATTA         = 2,
    SOURCE_DOWNLOADER        = 3,
    SOURCE_LOCAL             = 4,
    SOURCE_CHUNKS_DOWNLOADER = 5
}
--- @enum suricatta.ipc.RECOVERY_STATUS
--- Lua equivalent of `RECOVERY_STATUS` as in `include/swupdate_status.h`.
suricatta.ipc.RECOVERY_STATUS = {
    IDLE       = 0,
    START      = 1,
    RUN        = 2,
    SUCCESS    = 3,
    FAILURE    = 4,
    DOWNLOAD   = 5,
    DONE       = 6,
    SUBPROCESS = 7,
    PROGRESS   = 8
}
--- @enum suricatta.ipc.progress_cause
--- Lua equivalent of `progress_cause_t` as in `include/progress_ipc.h`.
suricatta.ipc.progress_cause = {
    CAUSE_NONE        = 0,
    CAUSE_REBOOT_MODE = 1,
}
--- Lua-alike of `progress_msg` as in `include/progress_ipc.h`.
--
--- @class suricatta.ipc.progress_msg
--- @field magic        number                         SWUpdate IPC magic number
--- @field status       suricatta.ipc.RECOVERY_STATUS  Update status
--- @field dwl_percent  number                         Percent of downloaded data
--- @field nsteps       number                         Total steps count
--- @field cur_step     number                         Current step
--- @field cur_percent  number                         Percent in current step
--- @field cur_image    string                         Name of the current image to be installed (max: 256 chars)
--- @field hnd_name     string                         Name of the running handler (max: 64 chars)
--- @field source       suricatta.ipc.sourcetype       The source that has triggered the update
--- @field info         string                         Additional information about the installation (max: 2048 chars)
--- @field jsoninfo     table                          If `info` is JSON, according Lua Table
--- Lua enum of IPC commands as in `include/network_ipc.h`.
--
-- `CMD_ENABLE` is not passed through and hence not in `ipc_commands`
-- as it's handled directly in `suricatta/suricatta.c`.
--
--- @type  {[string]: number}
--- @class suricatta.ipc.ipc_commands
--- @field ACTIVATION  number  0
--- @field CONFIG      number  1
--- @field GET_STATUS  number  3
--- Lua-alike of `ipc_message` as in `include/network_ipc.h`.
--
-- Note: Some members are deliberately not passed through to the Lua
-- realm such as `ipc_message.data.len` since that's transparently
-- handled by the C-to-Lua bridge.
-- Note: This is not a direct equivalent but rather a &quot;sensible&quot; selection
-- as, e.g., the `json` field is not present in `struct ipc_message`.
--
--- @class suricatta.ipc.ipc_message
--- @field magic     number                      SWUpdate IPC magic number
--- @field commands  suricatta.ipc.ipc_commands  IPC commands
--- @field cmd       number                      Command number, one of `ipc_commands`'s values
--- @field msg       string                      String data sent via IPC
--- @field json      table                       If `msg` is JSON, JSON as Lua Table
return suricatta
</pre>
<h2>CONFIG FOR HAWKBIT UNDER SSL/TLS USING PRIVATE CA / SUB CA</h2>
<p>A user-contributed recipe based on hawkBit (0.2.0-SNAPSHOT) + swupdate (v2018.03)</p> <h3>Purpose</h3>
<p>Use HTTPS on a hawkBit server to avoid server spoofing. Anonymous client connections are authorized.</p> <h3>Recipe</h3> <dl> 
<dt>1.</dt> 
<dd>On the PKI:</dd>
</dl><ul> <li>Create a pkcs#12 (<b>.p12</b>) file, rolling server key, server, private CA, sub CA certs into a single file.</li> <li>Use a password on the server key you won't be ashamed of.</li> <li>Also create a single <b>.pem</b> file for the private CA + sub-CA</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>On the hawkBit host:</dd>
</dl><ul> <li>hawkBit uses the Java KeyStore to access credentials, but a JKS is not designed apparently to hold CA certs, which is a problem for private CAs. The workaround is to make it gulp an entire pkcs#12 file.</li> <li>It looks like a JKS like this cannot have a password different from the one protecting the <b>.p12</b>. Keytool also seems to have a little tendency to destruct the <b>.jks</b> if you change your mind and want to change the password... Basically do everything you need with openssl and use only keytool for generating the <b>.jks</b> file.</li>
</ul>
<p>The following command imports a <b>.p12</b> into a &quot;pkcs12 Java keystore&quot;, keeping the same password:</p> 
<pre>keytool -importkeystore -srckeystore hb-pass.p12 -srcstoretype pkcs12 \
        -destkeystore hb-pass.jks -deststoretype pkcs12 \
        -alias 1 -deststorepass &lt;password_of_p12&gt;
</pre>
<p>Then you need to adapt <b>application.properties</b> of the hawkBit server to make use of the keystore. There are extra requirements to make hawkBit send artifacts via HTTPS.</p>
<p>This is the relevant part of <b>&lt;hawkBit dir&gt;/hawkbit-runtime/hawkbit-update-server/src/main/resources/application.properties</b>:</p> 
<pre># HTTPS mode working w/ swupdate
# See also https://docs.spring.io/spring-boot/docs/1.4.7.RELEASE/reference/html/howto-embedded-servlet-containers.html#howto-configure-ssl
#          https://github.com/eclipse/hawkbit/issues/618
#
# Need to run as root to use port 443
server.hostname=hb.domain
server.port=8443
#
# Overriding some of hawkbit-artifactdl-defaults.properties is required
hawkbit.artifact.url.protocols.download-http.protocol=https
hawkbit.artifact.url.protocols.download-http.port=8443
#
# Upgrades http:8443 to https:8443
# Would redirect + upgrade http:80 to https:443
security.require-ssl=true
server.use-forward-headers=true
#
# Server cert+key w/ private CA + subCA
# See also https://stackoverflow.com/questions/906402/how-to-import-an-existing-x509-certificate-and-private-key-in-java-keystore-to-u
#          http://cunning.sharp.fm/2008/06/importing_private_keys_into_a.html (2008, still relevant!?)
#
# File .jks is a .p12 imported via keytool. Only one password supported, set from openssl.
server.ssl.key-store=hb-pass.jks
server.ssl.key-password=password
server.ssl.key-store-password=password-yes_the_same_one
...
</pre>
<dl> 
<dt>3.</dt> 
<dd>On the swupdate client host(s):</dd>
</dl><ul> <li>The client needs the private CA certificate(s) to authenticate the server.</li> <li>There is a setting in swupdate to specify the path to a single CA cert, not a directory. Beyond that, libcurl looks into <b>/etc/ssl/certs</b>. So we're using a compound &quot;CA chain&quot; <b>.pem</b> file to hold both private CA and sub-CA in our preferred location.</li>
</ul>
<p>This is the relevant part of <b>/etc/swupdate/swupdate.conf</b>:</p> 
<pre>...
suricatta :
{
 tenant = &quot;default&quot;;
 id = &quot;machineID&quot;;
 url = &quot;https://hb.domain:8443&quot;;
 nocheckcert = false;
 cafile = &quot;/etc/swupdate/priv-cachain.pem&quot;; /* CA + sub CA in one file */
 /* sslkey = anon client: do not set; */
 /* sslcert = anon client: do not set; */
...
</pre>
<h2>SWUPDATE: API FOR EXTERNAL PROGRAMS</h2> <h3>Overview</h3>
<p>SWUpdate contains an integrated web-server to allow remote updating. However, which protocols are involved during an update is project specific and differs significantly. Some projects can decide to use FTP to load an image from an external server, or using even a proprietary protocol. The integrated web-server uses this interface.</p>
<p>SWUpdate has a simple interface to let external programs to communicate with the installer. Clients can start an upgrade and stream an image to the installer, querying then for the status and the final result. The API is at the moment very simple, but it can easily be extended in the future if new use cases will arise.</p> <h3>API Description</h3>
<p>The communication runs via Unix Domain Socket (UDS). The socket path is determined by</p> <ul> <li>the <b>CONFIG_SOCKET_CTRL_PATH</b> compile-time configuration,</li> <li><b>$RUNTIME_DIRECTORY/sockinstctrl</b> if <b>$RUNTIME_DIRECTORY</b> is set,</li> <li><b>$TMPDIR/sockinstctrl</b> if <b>$TMPDIR</b> is set, or</li> <li><b>/tmp/sockinstctrl</b>,</li>
</ul><p>in this order, and taken over from systemd or created by SWUpdate. An example using the direct socket approach is in <i>tools/swupdate-ipc.c</i>. The recommended approach though is to use the Client Library.</p>
<p>The exchanged packets are described in network_ipc.h</p> 
<pre>typedef struct {
        int magic;
        int type;
        msgdata data;
} ipc_message;
</pre>
<p>Where the fields have the meaning:</p> <ul> <li>magic : a magic number as simple proof of the packet</li> <li>type : one of REQ_INSTALL, ACK, NACK, GET_STATUS, POST_UPDATE, SWUPDATE_SUBPROCESS, SET_AES_KEY</li> <li>msgdata : a buffer used by the client to send the image or by SWUpdate to report back notifications and status.</li>
</ul><p>The client sends a REQ_INSTALL packet and waits for an answer. SWUpdate sends back ACK or NACK, if for example an update is already in progress.</p>
<p>After the ACK, the client sends the whole image as a stream. SWUpdate expects that all bytes after the ACK are part of the image to be installed. SWUpdate recognizes the size of the image from the CPIO header. Any error lets SWUpdate to leave the update state, and further packets will be ignored until a new REQ_INSTALL will be received. [image]</p>
<p>It is recommended to use the client library to communicate with SWUpdate. On the lower level with direct socket communication, it cannot be guaranteed that the structures will remain compatible in the future. The client library was affected by this issue, too, and it is changed to accept an opaque interface that will survive API changes. Compatibility layers could be added on-demand in the future due to API changes.</p> <h3>Client Library</h3> <h3>Functions to start an update</h3>
<p>A library simplifies the usage of the IPC making available a way to start asynchronously an update.</p>
<p>The library consists of one function and several call-backs.</p> 
<pre>int swupdate_async_start(writedata wr_func, getstatus status_func,
        terminated end_func, void *req, ssize_t size)
typedef int (*writedata)(char **buf, int *size);
typedef int (*getstatus)(ipc_message *msg);
typedef int (*terminated)(RECOVERY_STATUS status);
</pre>
<p>swupdate_async_start creates a new thread and start the communication with SWUpdate, triggering for a new update. The wr_func is called to get the image to be installed. It is responsibility of the callback to provide the buffer and the size of the chunk of data.</p>
<p>The getstatus call-back is called after the stream was downloaded to check how upgrade is going on. It can be omitted if only the result is required.</p>
<p>The terminated call-back is called when SWUpdate has finished with the result of the upgrade.</p>
<p>An example using this library is in <i>tools/swupdate-client.c</i>.</p>
<p>The <i>req</i> structure is casted to void to ensure API compatibility. A user should instantiate it as <i>struct swupdate_request</i>. This contains fields that can control the update process:</p> 
<pre>struct swupdate_request {
        unsigned int apiversion;
        sourcetype source;
        int dry_run;
        size_t len;
        char info[512];
        char software_set[256];
        char running_mode[256];
};
</pre>
<p>A user should first call <i>swupdate_prepare_req()</i></p> 
<pre>void swupdate_prepare_req(struct swupdate_request *req);
</pre>
<p>This fills the request structure with default values. After that, the user can fill the other fields as:</p> <ul> <li><i>sourcetype</i> : one of SOURCE_UNKNOWN, SOURCE_WEBSERVER, SOURCE_SURICATTA, SOURCE_DOWNLOADER, SOURCE_LOCAL</li> <li><i>dry_run</i> : one of RUN_DEFAULT (set from command line), RUN_DRYRUN, RUN_INSTALL.</li> <li><i>info, len</i> : a variable length data that can be forwarded to the progress interface. The installer in SWUpdate does not evaluate it.</li> <li><i>software_set</i> and <i>running_mode</i> : this allows one to set the <i>selection</i> for the update, it should be accepted by swupdate (-q, --accepted-select option when swupdate is launched).</li>
</ul>
<h3>Functions to set AES keys</h3>
<p>The key for decryption can be set with command line parameter (see <i>-K</i>), but it is possible to set it via IPC. In this way, each update could have a different key.</p> 
<pre>int swupdate_set_aes(char *key, char *ivt)
</pre>
<p>The key is for AES-256. The length for key and ivt are then defined by the algorithm and they are passed as ASCII string, so the length <i>must</i> be 64 bytes for key and 32 bytes for IVT.</p> <h3>Functions to control SWUpdate</h3> 
<pre>int ipc_send_cmd(ipc_message *msg);
</pre>
<p>ipc_send_cmd is used to send a command to a SWUpdate subprocess (as suricatta). The function is synchronous, that means it clocks until the subprocess has answered with ACK or NACK. This function sets <i>type</i> to SWUPDATE_SUBPROCESS. The caller must then set the other fields in message according to the destination. The msgdata field is a structure as:</p> 
<pre>struct {
   sourcetype source; /* Who triggered the update */
   int     cmd;       /* Optional encoded command */
   int     timeout;     /* timeout in seconds if an answer is expected */
   unsigned int len;    /* Len of data valid in buf */
   char    buf[2048];   /*
                         * Buffer that each source can fill
                         * with additional information
                         */
   }
</pre>
<p>The caller fills <i>source</i> with the subprocess that accepts the command. Values of cmd are in <i>network_ipc.h</i>.</p> <h3>Messages for suricatta</h3>
<p>suricatta accepts messages in JSON format. The message must be formatted in the <i>buf</i> field of the message data.</p> <h3>Setting the polling time</h3> 
<pre>{ &quot;polling&quot; : &lt;value in seconds, range 0..X&gt;}
</pre>
<p>Setting it to 0 has the special meaning that the polling time is retrieved from the Backend (if this is supported by the server).</p> <h3>Enable / disable Suricatta daemon</h3> 
<pre>{ &quot;enable&quot; : true }
{ &quot;enable&quot; : false }
</pre>
<h3>Set custom device attributes for Suricatta (for Hawkbit implementation)</h3> 
<pre>{ &quot;identify&quot; : [
    {
        &quot;name&quot;  : &quot;customizableAttributeOne&quot;,
        &quot;value&quot; : &quot;valueOne&quot;
    },
    {
        &quot;name&quot;  : &quot;customizableAttributeTwo&quot;,
        &quot;value&quot; : &quot;valueTwo&quot;
    }
]}
</pre>
<p>New attributes can be added at runtime, and existing attributes can be modified in the same way. Changes will be reflected on the server in the next poll iteration.</p> <h3>Trigger a check on the server</h3>
<p>This is useful in case the device is mostly offline, and when it is online, it should check immediately if an update exists and run it. In fact, after enabling the suricatta daemon, the update follows the usual states, and the daemon waits for a polling time before loading the new software. This command forces an update (if available) without changing the polling time.</p> 
<pre>{ &quot;trigger&quot; : true }
</pre>
<h3>Activate an already installed Software</h3>
<p>After a software was installed, the new software boots and if everything runs fine, an acknowledge should be sent to the hawkBit server. If this feature is used, for example to let the end user decide if the new software is accepted, the parameters used by the installation should be stored during the update process.</p> 
<pre>{ &quot;id&quot; : &lt;action id&gt;,
  &quot;finished&quot; : &quot;success&quot;, &quot;failure&quot;, &quot;none&quot;,
  &quot;execution&quot; : [&quot;closed&quot;, &quot;proceeding&quot;, canceled&quot;, &quot;rejected&quot;, &quot;resumed&quot;]
  &quot;details&quot; : [ ]
}
</pre>
<h3>Get hawkBit Server Status</h3>
<p>To provide the hawkBit server status to other processes, it can be requested by sending an empty message with message type CMD_GET_STATUS.</p>
<p>The response is a JSON object containing the hawkBit server status &lt;status&gt;. &lt;status&gt; is a number representing the value of the channel_op_res_t enum from channel_op_res.h. As the hawkBit server is polled, its status can only be updated when it has been polled. Therefore the response also contains the time &lt;time&gt;, when the hawkBit server has been polled the last time. It is provided as ISO 8601 date and time string. (2021-10-14T13:42:37.000+00)</p> 
<pre>{ &quot;server&quot; : {
                &quot;status&quot; : &lt;status&gt;
                &quot;time&quot; : &lt;time&gt;
             }
}
</pre>
<h3>API to the integrated Webserver</h3>
<p>The integrated Webserver provides REST resources to push a SWU package and to get some information about the update process. This API is based on HTTP standards. There are two kinds of interfaces:</p> <ul> <li>Install API to push a SWU and to restart the device after update.</li> <li>A WebSocket interface to send the status of the update process.</li>
</ul><h3>Install API</h3> 
<pre>POST /upload
</pre>
<p>This initiates an update: the initiator sends the request and starts to stream the SWU in the same way as described in API Description. The <b>POST /upload</b> request contains:</p> <ul> <li>the SWU file in its body</li> <li>the following header field</li>
</ul> <p><b>Content-Type: multipart/form-data; boundary...</b></p><p>For example to stream the SWU file and start the update procedure using <b>curl</b>:</p> 
<pre>curl -F file=@update_file.swu http://host:8080/upload
</pre>
<h3>Restart API</h3> 
<pre>POST /restart
</pre>
<p>If configured (see post update command), this request will restart the device.</p> <h3>WebSocket API</h3>
<p>The integrated Webserver exposes a WebSocket API. The WebSocket protocol specification defines ws (WebSocket) and wss (WebSocket Secure) as two new uniform resource identifier (URI) schemes that are used for unencrypted and encrypted connections, respectively and both of them are supported by SWUpdate. A WebSocket provides full-duplex communication but it is used in SWUpdate to send events to an external host after each change in the update process. The Webserver sends JSON formatted responses as results of internal events.</p>
<p>The response contains the field type, that defines which event is sent.</p> <h3>Event Type</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">type</td> <td>Description of event</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">status</td> <td>Event sent when SWUpdate's internal state changes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">source</td> <td>Event to inform from which interface an update is received</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">info</td> <td>Event with custom message to be passed to an external process</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">message</td> <td>Event that contains the error message in case of error</td> </tr> <tr> <td style="border-right-style: solid;">step</td> <td>Event to inform about the running update</td> </tr>
</table> <h3>Status Change Event</h3>
<p>This event is sent when the internal SWUpdate status change. Following status are supported:</p> 
<pre>IDLE
START
RUN
SUCCESS
FAILURE
DONE
</pre>
<p>Example:</p> 
<pre>{
        &quot;type&quot;: &quot;status&quot;,
        &quot;status&quot;: &quot;SUCCESS&quot;
}
</pre>
<h3>Source Event</h3>
<p>This event informs from which interface a SWU is loaded.</p> 
<pre>{
        &quot;type&quot;: &quot;source&quot;,
        &quot;source&quot;: &quot;WEBSERVER&quot;
}
</pre>
<p>The field <i>source</i> can have one of the following values:</p> 
<pre>UNKNOWN
WEBSERVER
SURICATTA
DOWNLOADER
LOCAL
</pre>
<h3>Info Event</h3>
<p>This event forwards all internal logs sent with level=INFO.</p> 
<pre>{
        &quot;type&quot;: &quot;info&quot;,
        &quot;source&quot;: &lt; text message &gt;
}
</pre>
<h3>Message Event</h3>
<p>This event contains the error message in case of failure.</p> <h3>Fields for message event</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">status</td> <td>&quot;message&quot;</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">level</td> <td>&quot;3&quot; in case of error, &quot;6&quot; as info</td> </tr> <tr> <td style="border-right-style: solid;">text</td> <td>Message associated to the event</td> </tr>
</table>
<p>Example:</p> 
<pre>{
        &quot;type&quot;: &quot;message&quot;,
        &quot;level&quot;: &quot;3&quot;,
        &quot;text&quot; : &quot;[ERROR] : SWUPDATE failed [0] ERROR core/cpio_utils.c : &quot;,
}
</pre>
<h3>Step event</h3>
<p>This event contains which is the current step running and which percentage of this step is currently installed.</p> <h3>Fields for step event</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">number</td> <td>total number of steps N for this update</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">step</td> <td>running step in range [1..N]</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">name</td> <td>filename of artifact to be installed</td> </tr> <tr> <td style="border-right-style: solid;">percent</td> <td>percentage of the running step</td> </tr>
</table>
<p>Example:</p> 
<pre>{
        &quot;type&quot;: &quot;step&quot;,
        &quot;number&quot;: &quot;7&quot;,
        &quot;step&quot;: &quot;2&quot;,
        &quot;name&quot;: &quot;rootfs.ext4.gz&quot;,
        &quot;percent&quot;: &quot;18&quot;
}
</pre>
<h2>GETTING INFORMATION ON RUNNING UPDATE</h2>
<p>It is often required to inform the operator about the status of the running update and not just to return if the update was successful or not. For example, if the target has a display or a remote interface, it can be forwarded which is reached percentage of the update to let estimate how much the update will still run. SWUpdate has an interface for this (&quot;progress API&quot;). An external process can register itself with SWUpdate, and it will receive notifications when something in the update was changed. This is different from the IPC API, because the last one is mainly used to transfer the SWU image, and it is only possible to poll the interface to know if the update is still running.</p> <h3>API Description</h3>
<p>An external process registers itself to SWUpdate with a connect() request to the domain socket &quot;/tmp/swupdateprog&quot; as per default configuration of SWUpdate. There is no information to send, and SWUpdate simply inserts the new connection into the list of processes to be informed. SWUpdate will send a frame back after any change in the update process with the following data (see include/progress_ipc.h):</p> 
<pre>struct progress_msg {
        unsigned int    magic;          /* Magic Number */
        unsigned int    status;         /* Update Status (Running, Failure) */
        unsigned int    dwl_percent;    /* % downloaded data */
        unsigned long long dwl_bytes;   /* total of bytes to be downloaded */
        unsigned int    nsteps;         /* No. total of steps */
        unsigned int    cur_step;       /* Current step index */
        unsigned int    cur_percent;    /* % in current step */
        char            cur_image[256]; /* Name of image to be installed */
        char            hnd_name[64];   /* Name of running handler */
        sourcetype      source;         /* Interface that triggered the update */
        unsigned int    infolen;        /* Len of data valid in info */
        char            info[2048];     /* additional information about install */
};
</pre>
<p>The single fields have the following meaning:</p> <ul> <li><i>magic</i> is not yet used, it could be added for simply verification of the frame.</li> <li><i>status</i> is one of the values in swupdate_status.h (START, RUN, SUCCESS, FAILURE, DOWNLOAD, DONE).</li> <li><i>dwl_percent</i> is the percentage of downloaded data when status = DOWNLOAD.</li> <li><i>dwl_bytes</i> is the total number of bytes that are to be downloaded.</li> <li><i>nsteps</i> is the total number of installers (handlers) to be run.</li> <li><i>cur_step</i> is the index of the running handler. cur_step is in the range 1..nsteps</li> <li><i>cur_percent</i> is the percentage of work done inside the current handler. This is useful when updating a slow interface, such as a slow flash, and signals which is the percentage of image already copied into the destination.</li> <li><i>cur_image</i> is the name of the image in sw-description that is currently being installed.</li> <li><i>hnd_name</i> reports the name of the running handler.</li> <li><i>source</i> is the interface that triggered the update.</li> <li><i>infolen</i> length of data in the following info field.</li> <li><i>info</i> additional information about installation.</li>
</ul>
<p>As an example for a progress client, <b>tools/swupdate-progress.c</b> prints the status on the console and drives &quot;psplash&quot; to draw a progress bar on a display.</p> <h2>LANGUAGE BINDINGS</h2> <h3>Overview</h3>
<p>In general, SWUpdate is agnostic to a particular language it is operated from, thanks to SWUpdate's socket-based control and progress APIs for external programs. As long as the language of choice has proper socket (library) support, SWUpdate can be operated with it.</p>
<p>However, for convenience, a Lua language binding in terms of a shared library, currently <b>lua_swupdate.so.0.1</b>, is provided.</p> <h3>Lua Language Binding</h3>
<p>The Lua language binding is realized in terms of the <b>lua_swupdate</b> module that defines three bindings, namely for the control interface, the progress interface, and a convenience function yielding a table holding all local network interfaces including their IP addresses and submasks.</p>
<p>The <b>lua_swupdate</b> Lua module interface specification that details what functionality is made available by <b>bindings/lua_swupdate.c</b> is found in <b>bindings/lua_swupdate.lua</b>, reproduced for convenience in Section Lua Language Binding Interface Specification. It serves as reference, for mocking purposes, and type checking thanks to the EmmyLua-inspired annotations.</p>
<p>Note that, depending on the filesystem location of the Lua binding's shared library, Lua's <b>package.cpath</b> may have to be adapted by setting the environment variable <b>LUA_CPATH</b>, modifying <b>package.cpath</b> prior to a <b>require('lua_swupdate')</b>, or , as last resort, using <b>package.loadlib()</b> instead of <b>require('lua_swupdate')</b>.</p> <h3>Control Interface</h3>
<p>The <b>lua_swupdate</b> module's control interface binding conveniently makes SWUpdate's socket-based control API available to pure Lua.</p>
<p>The binding is captured in the <b>swupdate_control</b> object that is returned by a call to <b>swupdate.control()</b>. This object offers the three methods <b>connect()</b>, <b>write(&lt;chunkdata&gt;)</b>, and <b>close()</b>:</p>
<p>The <b>connect()</b> method initializes the connection to SWUpdate's control socket, sends <b>REQ_INSTALL</b>, and waits for <b>ACK</b> or <b>NACK</b>, returning the socket connection file descriptor, mostly for information purposes, or, in case of an error, <b>nil</b> plus an error message.</p>
<p>The artifact's data can then be sent to SWUpdate via the <b>write(&lt;chunkdata&gt;)</b> method, returning <b>true</b>, or, in case of errors, <b>nil</b> plus an error message.</p>
<p>Finally, the <b>close()</b> method closes the connection to SWUpdate's control socket after which it waits for SWUpdate to complete the update transaction and executes the post-install command, if given.</p>
<p>The following example snippet illustrates how to use the control interface binding:</p> 
<pre>local artifact = io.open(&quot;/some/path/to/artifact.swu&quot;, &quot;rb&quot; )
swupdate = require('lua_swupdate')
local ctrl = swupdate.control()
if not ctrl:connect() then
        -- Deliberately neglecting error message.
        io.stderr:write(&quot;Error connecting to SWUpdate control socket.\n&quot;)
        return
end
while true do
        local chunk = artifact:read(1024)
        if not chunk then break end
        if not ctrl:write(chunk) then
                -- Deliberately neglecting error message.
                io.stderr:write(&quot;Error writing to SWUpdate control socket.\n&quot;)
                break
        end
end
local res, msg = ctrl:close()
if not res then
        io.stderr:write(string.format(&quot;Error finalizing update: %s\n&quot;, msg))
end
</pre>
<h3>Progress Interface</h3>
<p>The <b>lua_swupdate</b> module's progress interface binding conveniently makes SWUpdate's socket-based progress API available to pure Lua.</p>
<p>The binding is captured in the <b>swupdate_progress</b> object that is returned by a call to <b>swupdate.progress()</b>. This object offers the three methods <b>connect()</b>, <b>receive()</b>, and <b>close()</b>:</p>
<p>The <b>connect()</b> method connects to SWUpdate's progress socket, waiting until the connection has been established. Note that it is only really required to explicitly call <b>connect()</b> to reestablish a broken connection as the <b>swupdate_progress</b> object's instantiation already initiates the connection.</p>
<p>The <b>receive()</b> method returns a table representation of the <b>struct</b> <b>progress_msg</b> described in the progress interface's API description.</p>
<p>The <b>close()</b> method deliberately closes the connection to SWUpdate's progress socket.</p> <h3>IPv4 Interface</h3>
<p>For convenience, the <b>lua_swupdate</b> module provides the <b>ipv4()</b> method returning a table holding the local network interfaces as the table's keys and their space-separated IP addresses plus subnet masks as respective values.</p> <h3>Lua Language Binding Interface Specification</h3> 
<pre>--[[
    SWUpdate IPC Lua Module Interface.
    Interface specification for the Lua IPC module.
    See: bindings/lua_swupdate.c
    Copyright (C) 2022, Siemens AG
    Author: Christian Storm &lt;christian.storm@siemens.com&gt;
    SPDX-License-Identifier: GPL-2.0-or-later
--]]
---@diagnostic disable: missing-return
---@diagnostic disable: unused-local
-- luacheck: no unused args
--- SWUpdate IPC Lua Module.
--- @class lua_swupdate
local lua_swupdate = {}
--- Get local IPv4 network interface(s) information.
--
-- The returned Table contains the network interface names
-- as keys and a space-separated IP address and subnet mask
-- as values, e.g., {['eth0']=&quot;192.168.1.1 255.255.255.0&quot;}.
--
--- @return table&lt;string, string&gt;
lua_swupdate.ipv4 = function() end
--- @enum lua_swupdate.RECOVERY_STATUS
--- Lua equivalent of `RECOVERY_STATUS` as in `include/swupdate_status.h`.
lua_swupdate.RECOVERY_STATUS = {
    IDLE       = 0,
    START      = 1,
    RUN        = 2,
    SUCCESS    = 3,
    FAILURE    = 4,
    DOWNLOAD   = 5,
    DONE       = 6,
    SUBPROCESS = 7,
    PROGRESS   = 8
}
--- @enum lua_swupdate.sourcetype
--- Lua equivalent of `sourcetype` as in `include/swupdate_status.h`.
lua_swupdate.sourcetype = {
    SOURCE_UNKNOWN           = 0,
    SOURCE_WEBSERVER         = 1,
    SOURCE_SURICATTA         = 2,
    SOURCE_DOWNLOADER        = 3,
    SOURCE_LOCAL             = 4,
    SOURCE_CHUNKS_DOWNLOADER = 5
}
--- Lua equivalent of `struct progress_msg` as in `include/progress_ipc.h`.
--- @class lua_swupdate.progress_msg
--- @field apiversion number  API Version for compatibility check
--- @field status     lua_swupdate.RECOVERY_STATUS  Update status, one of `lua_swupdate.RECOVERY_STATUS`'s values
--- @field download   number  Downloaded data percentage
--- @field source     lua_swupdate.sourcetype  Interface that triggered the update, one of `lua_swupdate.sourcetype`'s values
--- @field nsteps     number  Total number of steps
--- @field step       number  Current step
--- @field percent    number  Percentage done in current step
--- @field artifact   string  Name of image to be installed
--- @field handler    string  Name of running Handler
--- @field info       string  Additional information about installation
--- SWUpdate progress socket binding.
--
-- The returned Class Table contains methods to
-- interact with SWUpdate's progress socket.
--
lua_swupdate.progress = function()
    return {
        --- Connect to SWUpdate's progress socket.
        --
        --- @param  self  table   This `lua_swupdate.progress` instance
        --- @return number | nil  # The connection handle or nil in case of error
        --- @return nil | string  # nil or an error message in case of error
        connect = function(self) end,
        --- Receive data from SWUpdate's progress socket.
        --
        --- @param  self  table                        This `lua_swupdate.progress` instance
        --- @return table | lua_swupdate.progress_msg  # This `lua_swupdate.progress` instance on error or the received progress message
        --- @return nil                                # nil in case of error
        receive = function(self) end,
        --- Close connection to SWUpdate's progress socket.
        --
        --- @param  self  table  This `lua_swupdate.progress` instance
        --- @return table        # This `lua_swupdate.progress` instance
        close = function(self) end,
    }
end
--- SWUpdate control socket binding.
--
-- The returned Class Table contains methods to
-- interact with SWUpdate's control socket.
--
lua_swupdate.control = function()
    return {
        --- Connect to SWUpdate's control socket.
        --
        --- @param  self  table   This `lua_swupdate.control` instance
        --- @return number | nil  # Connection handle or nil in case of error
        --- @return nil | string  # nil or an error message in case of error
        connect = function(self) end,
        --- Write to connected SWUpdate control socket.
        --
        --- @param  self  table    This `lua_swupdate.control` instance
        --- @param  data  string   Chunk data to write to SWUpdate's control socket
        --- @return boolean | nil  # true or nil in case of error
        --- @return nil | string   # nil or an error message in case of error
        write = function(self, data) end,
        --- Close connection to SWUpdate's control socket.
        --
        --- @param  self  table    This `lua_swupdate.control` instance
        --- @return boolean | nil  # true or nil in case of error
        --- @return nil | string   # nil or an error message in case of error
        close = function(self) end,
    }
end
return lua_swupdate
</pre>
<h2>BOOTLOADER INTERFACE</h2> <h3>Overview</h3>
<p>SWUpdate has bindings to various bootloaders in order to store persistent state information across reboots. Currently, the following bootloaders are supported:</p> <ul> <li>A fake bootloader called &quot;Environment in RAM&quot;,</li> <li>EFI Boot Guard &lt;https://github.com/siemens/efibootguard&gt;,</li> <li>U-Boot &lt;https://www.denx.de/wiki/U-Boot&gt;, and</li> <li>GRUB &lt;https://www.gnu.org/software/grub/&gt;.</li>
</ul><p>The actual (sub)set of bootloaders supported is a compile-time choice. At run-time, the compile-time set default bootloader interface implementation is used unless overruled to use another bootloader interface implementation via the <b>-B</b> command line switch or a configuration file (via the <b>bootloader</b> setting in the <b>globals</b> section, see <b>examples/configuration/swupdate.cfg</b>).</p>
<p>Note that the run-time support for some bootloaders, currently U-Boot and EFI Boot Guard, relies on loading the respective bootloader's environment modification shared library at run-time. Hence, even if support for a particular bootloader is compiled-in, the according shared library must be present and loadable on the target system at run-time for using this bootloader interface implementation. This allows, e.g., distributions to ship a generic SWUpdate package and downstream integrators to combine this generic package with the appropriate bootloader by just providing its environment modification shared library.</p> <h3>Bootloader Interface Description</h3>
<p>The bootloader interface implementations are located in <b>bootloader/</b>. Each bootloader has to implement the interface functions as defined in <b>include/bootloader.h</b>, more precisely</p> 
<pre>char *env_get(const char *name);
int env_set(const char *name, const char *value);
int env_unset(const char *name);
int apply_list(const char *filename);
</pre>
<p>which retrieve a key's value from the bootloader environment, set a key to a value in the bootloader environment, delete a key-value pair from the bootloader environment, and apply the <b>key=value</b> pairs found in a file.</p>
<p>Then, each bootloader interface implementation has to register itself to SWUpdate at run-time by calling the <b>register_bootloader(const char *name,</b> <b>bootloader *bl)</b> function that takes the bootloader's name and a pointer to <b>struct bootloader</b> as in <b>include/bootloader.h</b> which is filled with pointers to the respective above mentioned interface functions. If the bootloader setup fails and hence it cannot be successfully registered, e.g., because the required shared library for environment modification cannot be loaded, <b>NULL</b> is to be returned as pointer to <b>struct bootloader</b>.</p>
<p>For example, assuming a bootloader named &quot;trunk&quot; and (static) interface functions implementations <b>do_env_{get,set,unset}()</b> as well as <b>do_apply_list()</b> in a <b>bootloader/trunk.c</b> file, the following snippet registers this bootloader to SWUpdate at run-time:</p> 
<pre>static bootloader trunk = {
    .env_get = &amp;do_env_get,
    .env_set = &amp;do_env_set,
    .env_unset = &amp;do_env_unset,
    .apply_list = &amp;do_apply_list
};
__attribute__((constructor))
static void trunk_probe(void)
{
    (void)register_bootloader(BOOTLOADER_TRUNK, &amp;trunk);
}
</pre>
<p>with</p> 
<pre>#define BOOTLOADER_TRUNK &quot;trunk&quot;
</pre>
<p>added to <b>include/bootloader.h</b> as a single central &quot;trunk&quot; bootloader name definition aiding in maintaining the uniqueness of bootloader names. This new &quot;trunk&quot; bootloader should also be added to the Suricatta Lua Module interface specification's bootloader Table <b>suricatta.bootloader.bootloaders = { ... }</b> in <b>suricatta/suricatta.lua</b>.</p>
<p><b>Attention:</b></p> <p>Take care to uniquely name the bootloader.</p><p>See, e.g., <b>bootloader/{uboot,ebg}.c</b> for examples of a bootloader using a shared environment modification library and <b>bootloader/{grub,none}.c</b> for a simpler bootloader support example.</p> <h3>Bootloader Build System Integration</h3>
<p>A bootloader support implementation needs to be registered to the kconfig build system.</p>
<p>First, the bootloader support implementation, named &quot;trunk&quot; and implemented in <b>bootloader/trunk.c</b> for example, needs to be added to <b>bootloader/Kconfig</b> in the <b>Bootloader Interfaces</b> menu as follows:</p> 
<pre>...
menu &quot;Bootloader&quot;
menu &quot;Bootloader Interfaces&quot;
...
config BOOTLOADER_TRUNK
    bool &quot;TrUnK Bootloader&quot;
    help
      Support for the TrUnK Bootloader
      https://github.com/knurt/trunk
</pre>
<p>Then, in order to enable the compile-time selection of the &quot;trunk&quot; bootloader as default, add a section to the <b>Default Bootloader Interface</b> choice submenu of the <b>Bootloader</b> menu as follows:</p> 
<pre>choice
    prompt &quot;Default Bootloader Interface&quot;
    help
      Default bootloader interface to use if not explicitly
      overridden via configuration or command-line option
      at run-time.
...
config BOOTLOADER_DEFAULT_TRUNK
    bool &quot;TrUnK&quot;
    depends on BOOTLOADER_TRUNK
    help
      Use TrUnK as default bootloader interface.
</pre>
<p>Finally, <b>bootloader/Makefile</b> needs to be adapted to build the &quot;trunk&quot; bootloader support code, given <b>BOOTLOADER_TRUNK</b> was enabled:</p> 
<pre>obj-$(CONFIG_BOOTLOADER_TRUNK) += trunk.o
</pre>
<p>If the &quot;trunk&quot; bootloader, for example, requires loading a shared environment modification library, then <b>Makefile.flags</b> needs to be adapted as well, e.g., as follows:</p> 
<pre>ifeq ($(CONFIG_BOOTLOADER_TUNK),y)
LDLIBS += dl
endif
</pre>
<h2>META-SWUPDATE: BUILDING WITH YOCTO</h2> <h3>Overview</h3>
<p>The Yocto-Project &lt;http://www.yoctoproject.org&gt; is a community project under the umbrella of the Linux Foundation that provides tools and template to create the own custom Linux-based software for embedded systems.</p>
<p>Add-on features can be added using <i>layers</i>. meta-swupdate &lt;https://github.com/sbabic/meta-swupdate.git&gt; is the layer to cross-compile the SWUpdate application and to generate the compound SWU images containing the release of the product. It contains the required changes for mtd-utils and for generating Lua. Using meta-SWUpdate is a straightforward process. As described in Yocto's documentation about layers, you should include it in your <i>bblayers.conf</i> file to use it.</p>
<p>Add meta-SWUpdate as usual to your bblayers.conf. You have also to add meta-oe to the list.</p>
<p>In meta-SWUpdate there is a recipe to generate an initrd with a rescue system with SWUpdate. Use:</p> 
<pre>MACHINE=&lt;your machine&gt; bitbake swupdate-image
</pre>
<p>You will find the result in your tmp/deploy/&lt;your machine&gt; directory. How to install and start an initrd is very target specific - please check in the documentation of your bootloader.</p> <h3>What about libubootenv ?</h3>
<p>This is a common issue when SWUpdate is built. SWUpdate depends on this library, that is generated from the U-Boot's sources. This library allows one to safe modify the U-Boot environment. It is not required if U-Boot is not used as bootloader. If SWUpdate cannot be linked, you are using an old version of U-Boot (you need at least 2016.05). If this is the case, you can add your own recipe for the package u-boot-fw-utils, adding the code for the library.</p>
<p>It is important that the package u-boot-fw-utils is built with the same sources of the bootloader and for the same machine. In fact, the target can have a default environment linked together with U-Boot's code, and it is not (yet) stored into a storage. SWUpdate should be aware of it, because it cannot read it: the default environment must be linked as well to SWUpdate's code. This is done inside the libubootenv.</p>
<p>If you build for a different machine, SWUpdate will destroy the environment when it tries to change it the first time. In fact, a wrong default environment is taken, and your board won't boot again.</p>
<p>To avoid possible mismatch, a new library was developed to be hardware independent. A strict match with the bootloader is not required anymore. The meta-swupdate layer contains recipes to build the new library (<i>libubootenv</i>) and adjust SWUpdate to be linked against it. To use it as replacement for u-boot-fw-utils:</p> <ul> <li>set PREFERRED_PROVIDER_u-boot-fw-utils = &quot;libubootenv&quot;</li> <li>add to SWUpdate config:</li>
</ul>

<pre>CONFIG_UBOOT=y
</pre>
<p>With this library, you can simply pass the default environment as file (u-boot-initial-env). It is recommended for new project to switch to the new library to become independent from the bootloader.</p> <h3>The swupdate class</h3>
<p>meta-swupdate contains a class specific for SWUpdate. It helps to generate the SWU image starting from images built inside the Yocto. It requires that all components, that means the artifacts that are part of the SWU image, are present in the Yocto's deploy directory. This class should be inherited by recipes generating the SWU. The class defines new variables, all of them have the prefix <i>SWUPDATE_</i> in the name.</p> <dl> 
<dt>•</dt> 
<dd><b>SWUPDATE_IMAGES</b> : this is a list of the artifacts to be packaged together. The list contains the name of images without any extension for MACHINE or filetype, that are added automatically. Example :</dd>
</dl>
<pre>SWUPDATE_IMAGES = &quot;core-image-full-cmdline uImage&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd><b>SWUPDATE_IMAGES_FSTYPES</b> : extension of the artifact. Each artifact can have multiple extension according to the IMAGE_FSTYPES variable. For example, an image can be generated as tarball and as UBIFS for target. Setting the variable for each artifact tells the class which file must be packed into the SWU image.</dd>
</dl>
<pre>SWUPDATE_IMAGES_FSTYPES[core-image-full-cmdline] = &quot;.ubifs&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd><b>SWUPDATE_IMAGES_NOAPPEND_MACHINE</b> : flag to use drop the machine name from the artifact file. Most images in <i>deploy</i> have the name of the Yocto's machine in the filename. The class adds automatically the name of the MACHINE to the file, but some artifacts can be deployed without it.</dd>
</dl>
<pre>SWUPDATE_IMAGES_NOAPPEND_MACHINE[my-image] = &quot;1&quot;
</pre>
<ul> <li><b>SWUPDATE_SIGNING</b> : if set, the SWU is signed. There are 3 allowed values: RSA, CMS, CUSTOM. This value determines used signing mechanism.</li> <li><b>SWUPDATE_SIGN_TOOL</b> : instead of using openssl, use SWUPDATE_SIGN_TOOL to sign the image. A typical use case is together with a hardware key. It is available if SWUPDATE_SIGNING is set to CUSTOM</li> <li><b>SWUPDATE_PRIVATE_KEY</b> : this is the file with the private key used to sign the image using RSA mechanism. Is available if SWUPDATE_SIGNING is set to RSA.</li> <li><b>SWUPDATE_PASSWORD_FILE</b> : an optional file containing the password for the private key. It is available if SWUPDATE_SIGNING is set to RSA.</li> <li><b>SWUPDATE_CMS_KEY</b> : this is the file with the private key used in signing process using CMS mechanism. It is available if SWUPDATE_SIGNING is set to CMS.</li> <li><b>SWUPDATE_CMS_CERT</b> : this is the file with the certificate used in signing process using CMS method. It is available if SWUPDATE_SIGNING is set to CMS.</li> <li><b>SWUPDATE_AES_FILE</b> : this is the file with the AES password to encrypt artifact. A new <i>fstype</i> is supported by the class (type: <i>enc</i>). SWUPDATE_AES_FILE is generated as output from openssl to create a new key with</li>
</ul> 
<pre>openssl enc -aes-256-cbc -k &lt;PASSPHRASE&gt; -P -md sha1 -nosalt &gt; $SWUPDATE_AES_FILE
</pre>
<p>To use it, it is enough to add IMAGE_FSTYPES += &quot;enc&quot; to the artifact. SWUpdate supports decryption of compressed artifact, such as</p> 
<pre>IMAGE_FSTYPES += &quot;.ext4.gz.enc&quot;
</pre>
<h3>Automatic sha256 in sw-description</h3>
<p>The swupdate class takes care of computing and inserting sha256 hashes in the sw-description file. The attribute <i>sha256</i> <b>must</b> be set in case the image is signed. Each artifact must have the attribute:</p> 
<pre>sha256 = &quot;$swupdate_get_sha256(artifact-file-name)&quot;
</pre>
<p>For example, to add sha256 to the standard Yocto core-image-full-cmdline:</p> 
<pre>sha256 = &quot;$swupdate_get_sha256(core-image-full-cmdline-machine.ubifs)&quot;;
</pre>
<p>The name of the file must be the same as in deploy directory.</p> <h3>BitBake variable expansion in sw-description</h3>
<p>To insert the value of a BitBake variable into the update file, pre- and postfix the variable name with &quot;@@&quot;. For example, to automatically set the version tag:</p> 
<pre>version = &quot;@@DISTRO_VERSION@@&quot;;
</pre>
<h3>Automatic versions in sw-description</h3>
<p>By setting the version tag in the update file to <i>$swupdate_get_pkgvar(&lt;package-name&gt;)</i> it is automatically replaced with <i>PV</i> from BitBake's package-data-file for the package matching the name of the provided &lt;package-name&gt; tag. For example, to set the version tag to <i>PV</i> of package <i>u-boot</i>:</p> 
<pre>version = &quot;$swupdate_get_pkgvar(u-boot)&quot;;
</pre>
<p>To automatically insert the value of a variable from BitBake's package-data-file different to <i>PV</i> (e.g. <i>PKGV</i>) you can append the variable name to the tag: <i>$swupdate_get_pkgvar(&lt;package-name&gt;@&lt;package-data-variable&gt;)</i> For example, to set the version tag to <i>PKGV</i> of package <i>u-boot</i>:</p> 
<pre>version = &quot;$swupdate_get_pkgvar(u-boot@PKGV)&quot;;
</pre>
<h3>Using checksum for version</h3>
<p>It is possible to use the hash of an artifact as the version in order to use &quot;install-if-different&quot;. This allows versionless artifacts to be skipped if the artifact in the update matches the currently installed artifact.</p>
<p>In order to use the hash as the version, the sha256 hash file placeholder described above in Automatic sha256 in sw-description must be used for version.</p>
<p>Each artifact must have the attribute:</p> 
<pre>version = &quot;@artifact-file-name&quot;
</pre>
<p>The name of the file must be the same as in deploy directory.</p> <h3>Template for recipe using the class</h3> 
<pre>DESCRIPTION = &quot;Example recipe generating SWU image&quot;
SECTION = &quot;&quot;
LICENSE = &quot;&quot;
# Add all local files to be added to the SWU
# sw-description must always be in the list.
# You can extend with scripts or whatever you need
SRC_URI = &quot; \
    file://sw-description \
    &quot;
# images to build before building swupdate image
IMAGE_DEPENDS = &quot;core-image-full-cmdline virtual/kernel&quot;
# images and files that will be included in the .swu image
SWUPDATE_IMAGES = &quot;core-image-full-cmdline uImage&quot;
# a deployable image can have multiple format, choose one
SWUPDATE_IMAGES_FSTYPES[core-image-full-cmdline] = &quot;.ubifs&quot;
SWUPDATE_IMAGES_FSTYPES[uImage] = &quot;.bin&quot;
inherit swupdate
</pre>
<h3>Simplified version for just image</h3>
<p>In many cases there is a single image in the SWU. This is for example when just rootfs is updated. The generic case described above required an additional recipe that must be written and maintained. For this reason, a simplified version of the class is introduced that allowed to build the SWU from the image recipe.</p>
<p>Users just need to import the <i>swupdate-image</i> class. This already sets some variables. A sw-description must still be added into a <i>files</i> directory, that is automatically searched by the class. User still needs to set SWUPDATE_IMAGE_FSTYPES[<i>your image</i>] to the fstype that should be packed into the SWU - an error is raised if the flag is not set.</p>
<p>In the simple way, your recipe looks like</p> 
<pre>&lt;your original recipe code&gt;
SWUPDATE_IMAGES_FSTYPES[&lt;name of your image&gt;] = &lt;fstype to be put into SWU&gt;
inherit swupdate-image
</pre>
<h3>SWU image content's encryption</h3>
<p>The swupdate class is able to encrypt the contents of the SWU image. In order to do so first check that SWUpdate is compiled with <b>CONFIG_ENCRYPTED_IMAGES=y</b> enabled. Then set <b>SWUPDATE_AES_FILE</b> to the full path of the key. Finally, for each content you want to encrypt, on your SWU image recipe add:</p> 
<pre>SWUPDATE_IMAGES_ENCRYPTED[content] = &quot;1&quot;
</pre>
<p>Where <b>content</b> matches the files described on <b>sw-description</b>.</p>
<p>If you want to encrypt sw-description check that SWUpdate is being compiled with <b>CONFIG_ENCRYPTED_SW_DESCRIPTION=y</b> and then set the following on your SWU image recipe:</p> 
<pre>SWUPDATE_ENCRYPT_SWDESC = &quot;1&quot;
</pre>
<p>Do not forget to add <b>encrypted = true;</b> on each of the contents that will require decryption on the <b>sw-description</b> file.</p>
<p>Expanding on the previous example:</p> 
<pre>DESCRIPTION = &quot;Example recipe generating SWU image&quot;
SECTION = &quot;&quot;
LICENSE = &quot;&quot;
# Add all local files to be added to the SWU
# sw-description must always be in the list.
# You can extend with scripts or whatever you need
SRC_URI = &quot; \
    file://sw-description \
    &quot;
# images to build before building swupdate image
IMAGE_DEPENDS = &quot;core-image-full-cmdline virtual/kernel&quot;
# images and files that will be included in the .swu image
SWUPDATE_IMAGES = &quot;core-image-full-cmdline uImage&quot;
# a deployable image can have multiple format, choose one
SWUPDATE_IMAGES_FSTYPES[core-image-full-cmdline] = &quot;.ubifs&quot;
SWUPDATE_IMAGES_FSTYPES[uImage] = &quot;.bin&quot;
SWUPDATE_IMAGES_ENCRYPTED[core-image-full-cmdline.ubifs] = &quot;1&quot;
SWUPDATE_IMAGES_ENCRYPTED[uImage] = &quot;1&quot;
SWUPDATE_ENCRYPT_SWDESC = &quot;1&quot;
inherit swupdate
</pre>
<h3>What about grub ?</h3>
<p>In order to use swupdate with grub, swupdate needs to be configured to use grub. Some of the imporatant configurations are <b>CONFIG_GRUBENV_PATH=&quot;/path/to/grubenv&quot;</b>, where <b>&quot;/path/to/grubenv&quot;</b> is thepath to grub environment. Example: &quot;/boot/EFI/BOOT/grubenv&quot;.</p>
<p>The grubenv file should be created using grub-editenv tool, because it is a <b>1024-byte file</b>, therefore, any modification using nano or vim will only corrupt the file, and grub will not be able to use it.</p>
<p>You can create a grubenv file using these commands for instance:</p> 
<pre>GRUBENV=&quot;/path/to/grubenv&quot;
grub-editenv $GRUBENV create
grub-editenv $GRUBENV set rootfs=2
grub-editenv $GRUBENV set kernel=2
</pre>
<p>grub-editenv is a tool that is integrated to yocto.</p>
<p>When the grubenv file is created, grub should be configured to use it. This configuration should be in the configuration file grub.cfg. Here is an example of grub.cfg that loads the environment file before booting:</p> 
<pre># Take a kernel and a rootfs by default in case grubenv is corrupted
rootfs=1
kernel=1
serial --unit=0 --speed=115200 --word=8 --parity=no --stop=1
default=boot
# set timeout to zero to boot without timeout
timeout=0
# load grubenv the environment file that contains the value of rootfs and kernel variables
load_env -f &quot;/path/to/grubenv&quot;
# detect which memory contains 5 partitions
for i in 1 2 3 4 5; do  if [ -d (hd${i},gpt5)/ ]; then drive=${i};fi ; done
# detect which rootfs should we boot with
if [ ${rootfs} = &quot;1&quot; ]; then rootfs_part=4 ; elif [ ${rootfs} = &quot;2&quot; ]; then rootfs_part=5 ; fi
# detect which kernel should we boot with
if [ ${kernel} = &quot;1&quot; ]; then kernel_part=&quot;(hd${drive},gpt2)&quot; ; elif [ ${kernel} = &quot;2&quot; ]; then kernel_part=&quot;(hd${drive},gpt3)&quot; ; fi
# The menuentry that is used to boot (more can be added if it is wanted)
menuentry 'boot'{
linux ${kernel_part}/bzImage root=/dev/mmcblk1p${rootfs_part} rw rootwait quiet console=ttyS2,115200 console=tty0 panic=5
}
</pre>
<p>The grub.cfg above is merely an example, and can be modified as the user wants to, as long as it loads the environment variables,and it boots correctly using these environment variables.</p> <h2>SWUPDATE BEST PRACTICE</h2>
<p>This is intended as general rule to integrate SWUpdate into a custom project.</p>
<p>SWUpdate is an update agent and it is thought to be a framework. This means it is highly configurable and SWUpdate should be configured to fit into a project, not vice versa. SWUpdate makes just a few requirements on the system and it has no fixed update schema. There is no restriction on how many partitions or which storage you are using. In some more complex cases, the update depends on a lot of conditions, and SWUpdate can run differently according to the <i>mode</i> a device is started in. Think about SWUpdate not being a ready-to-use updater but a framework, and hence you should first write a meaningful:</p> <h3>Update Concept</h3>
<p>Take your time and write first an update concept for your device. It is not wasted time. You have to imagine conditions when an update is not working, and try to write down the use cases when an update can fail and how the device can be restored. SWUpdate installs new software, but a successful update means that the new software is started and runs flawlessly. The interface with the bootloader (or the one that starts the software) must be checked in details. A successful update means:</p> <ul> <li>SWUpdate runs successfully,</li> <li>the device reboots,</li> <li>the bootloader can start the new software, and</li> <li>the new software runs, makes some consistency checks, and declares that the transaction (that is from old to new software) is terminated.</li>
</ul><p>This means that some coordination between the bootloader and the update agent is necessary. In most cases, this is done via persistent variables that are available to both SWUpdate and the bootloader. SWUpdate has two built-in variables:</p> <ul> <li><i>recovery_status</i>: this is set when SWUpdate starts to write to the device, and it is unset after the installation completed with success or it is set to <i>failed</i> in case of error. A bootloader can use it to check if an update was interrupted. This is a must in case a single copy of the software is on the device.</li> <li><i>ustate</i>: this triggers a state machine. SWUpdate sets it to <i>1</i> (INSTALL) after an update. The bootloader can use it to check whether a new software must be tested. The bootloader should implement a counter mechanism to check how many times it tried to start a new software. When a threshold is reached, the bootloader should declare the new software as buggy, and proceed with a fallback in case the old software is available.</li>
</ul><p>A <i>fallback</i> is always initiated by the bootloader, because it knows if the new software is running. It should toggle the copies and start the old software set. To communicate this to user space and to SWUpdate, the bootloader sets the <i>ustate</i> variable to <i>3</i> (FAILED). SWUpdate uses this information in case the result must be forwarded to an external server (like a backend). There is a time window when a fallback can take place. In fact, after a reboot and some attempts, the update transaction is declared successful or failed, and later a new update can be executed. When a new update runs, the status of the stand-by copy is unknown, because it could be the result of an interrupted update. Running an incomplete software can lead to unpredictable results and must be strongly avoided. A common pattern for a toggling in the bootloader is:</p> <ul> <li><i>ustate</i> is not set or set to <i>0</i> (no update pending). The bootloader runs the configured copy and won't ever toggle. In case of failure, a rescue system can be started if available.</li> <li><i>ustate</i> is set to <i>1</i> (INSTALLED): the new software is under test. The bootloader initiates a fallback if the new software is not running and sets <i>ustate</i> to <i>3</i> (FAILED). If the new software runs, it is the duty of user space (often SWUpdate or the init script for SWUpdate) to reset <i>ustate</i> to <i>0</i>. Note that resetting the variable is project specific, and it could be set as last action after having sufficiently checked that the new software is running. This includes performing in the application a database migration, starting communicating with peers, whatever.</li>
</ul><p>A possible diagram is shown in next picture - it is not supposed to work with any project, but it gives an idea how fallback is working together with the bootloaders. [image]</p>
<p>Check in advance which security topics are relevant for your project. This includes:</p> <ul> <li>signed images (SWU is verified before installing), and then which crypto mechanism is used (RSA keys, certificates, PKI)</li> <li>encryption for artifacts</li> <li>under which user and group SWUpdate and other components are allowed to run. Set user id and group id if not <i>root</i> in <i>swupdate.cfg</i>.</li> <li>if any version can be installed or if you forbid a downgrade, and then be sure to pass the range of versions you allow via <i>--M</i>, <i>-R</i> and <i>--max-version</i>.</li> <li>hardware-software compatibility check and how your device knows which hardware revision is running.</li>
</ul><h3>Reduce dependencies to minimum</h3>
<p>An update should be possible in any condition. Even if the system is degraded or in a bad shape, if an update can work, the device can be functional again without returning it back to the factory. SWUpdate is thought to be self contained: that means it does not make use of external tools. If your system is degraded and filesystems get corrupted, there are less chances to restore it if the update calls external tools. SWUpdate is started at boot time and there are good chances it succeeds even if your system has some (software) flaws. Be careful to make an update depending on your application or try to reduce the dependencies. In fact, the application is updated often and an introduction of new bugs can make the device no longer updatable. Take the dependencies under control, and if you have any, be sure that the update is still working. You can fix any bugs if the update works, but not anymore if the device cannot be updated.</p> <h3>Make a risk analysis</h3>
<p>A more accurate analysis brings less surprises in the field. Think twice about what you want to update, which components should be updated, and the risks of updating a single point of failure. Very often, this means the bootloader. Compare risks and benefits: it happens in many projects that having the possibility (with some risk) to update the bootloader is better that returning the devices back to service. A cost / benefits analysis should be part of the integration of the update agent.</p> <h3>SWUpdate builtin configuration</h3>
<p>SWUpdate has a compile time configuration. The default configuration delivered with <i>meta-swupdate</i> is not suitable for most projects. The easy way to check configuration in Yocto is to run:</p> 
<pre>bitbake -c menuconfig swupdate
</pre>
<p>Outside Yocto, just run in SWUpdate's sources:</p> 
<pre>make menuconfig
</pre>
<p>Check security, bootloader, and which handlers should be installed. They depend strongly on your project. If you build with OE, add a <i>swupdate_%.bbappend</i> to one of your layers, and put the resulting configuration file as <i>defconfig</i> that can be fetched. Please review the following configuration:</p> <ul> <li>Security settings</li> <li>Interfaces required (where the software is coming from). Disable the interface you do not need.</li> <li>Handlers required for your project. Disable what you do not need, but consider if you could need some of them in future. As example, you can safely disable <i>ubivol</i> if you do not use raw NAND, but you can let <i>archive</i> enabled if you plan to install artifacts from tarballs in future.</li> <li>It is highly recommended to enable Lua to extend runtime behavior.</li>
</ul><h3>SWUpdate startup</h3>
<p>An easy way to start SWUpdate is provided only with meta-swupdate and Yocto. A generic SystemV init script or a systemd unit for SWUpdate are executing a script <i>swupdate.sh</i>, that is delivered together with the SWUpdate binaries. The script goes through <i>/etc/swupdate/conf.d/</i> and sources all found files. The integrator can use a set of predefined variables to configure SWUpdate's command line parameters.</p> <ul> <li><i>SWUPDATE_WEBSERVER_ARGS</i> : This string is passed if the webserver must be started. It consists of the webserver specific parameters. If this variable is set, the script will add <i>-w</i> to the list of parameters. Note: meta-swupdate contains a default configuration for SWUPDATE_WEBSERVER_ARGS, that uses /www as document root for the Website and default port 8080.</li> <li><i>SWUPDATE_SURICATTA_ARGS</i> : Suricatta (backend) specific parameters. There is no default.</li> <li><i>SWUPDATE_ARGS</i> : Parameters not belonging to Webserver or Suricatta.</li>
</ul><p>Note that <i>swupdate.sh</i> sources the files in sorted order, so it is possible to override the variables with a configuration file whose filename is loaded at the end. Preferred style is to use SystemV like names, for example <i>10-webserver</i>, <i>11-suricatta</i>, and so on.</p> <h3>Write sw-description</h3>
<p><i>sw-description</i> is the central file that describes a new software release and how a release must be installed. It should be a consequence of the update concept. There is not a single right way. SWUpdate heavily uses 'selections' and links to extract just one part of the whole <i>sw-description</i>, that can be used for different situations and different ways to run the device. One use case for selections is to implement the dual-copy (often referred to as A/B) mode: one selection contains instructions for one copy, the other for the second copy. Which copy is the stand-by must be detected before running SWUpdate and passed via the <i>-e &lt;selection,mode&gt;</i> switch. Other methods set up a link to the standby storage (like <i>/dev/standby</i>) during boot. Or the standby device can be detected at runtime with an <i>embedded-script</i>, as part of <i>sw-description</i>, with Lua code. Please note that for the last case, SWUpdate is extended with functions exported to the Lua context that simplify the detection. SWUpdate exports a <i>getroot()</i> function that returns type and value for the device used as rootfs. See SWUpdate documentation for a complete list of functions exported by SWUpdate that can be used in Lua. An embedded Lua script must just start with</p> 
<pre>require ('swupdate')
</pre>
<p>to make use of them.</p> <h3>Use OE variables as much as possible</h3>
<p>meta-swupdate replaces a special construct in <i>sw-description</i> with the values of build variables. The recognized construct in <i>sw-description</i> is delimited by <i>@@</i>, that is <i>@@VARIABLE-NAME@@</i>. The exception (for compatibility reasons) is the automatic generation of <i>sha256</i>. The syntax in that case is :</p> 
<pre>sha256 = &quot;$swupdate_get_sha256(&lt;name of artifact&gt;)&quot;
</pre>
<p>You can again use variable substitution for artifact names. Example:</p> 
<pre>sha256 = &quot;$swupdate_get_sha256(@@SYSTEM_IMAGE@@-@@MACHINE@@@@SWUPDATE_IMAGES_FSTYPES[@@SYSTEM_IMAGE@@]@@)&quot;;
</pre>
<p>Please note that each variable is double delimited (at the beginning and at the end) by <i>@@</i>.</p> <h3>Deliver your scripts instead of relying on them being installed</h3>
<p>You have the freedom to call any tools during an update. However, take care if you are using some tools from the running rootfs / current software. This implies that the current software is running flawlessly, as well as the tools you are calling. And this may not always be the case.</p> <h3>Prefer Lua to shell scripts</h3>
<p>Shell scripts are very popular, and they are often used even when they are not strictly required. They can raise security issues. In fact, take as example a simple shell script. Goal of rootkits is often the shell, because taking control of the shell means to control the whole device. If the shell is compromised, the whole system is compromised. Running a shell script means that SWUpdate should call &quot;fork&quot; followed by an &quot;exec&quot;. This means also that many resources are duplicated in the child process, and it could cause a further problem if system is getting rid of resources. A better approach is to use Lua and to deliver the scripts inside the SWU. In fact, the Lua interpreter is linked to SWUpdate and runs in context of the SWUpdate process without forking a child process. Shell is not involved at all. Of course, Lua scripts should be written to be self-contained, too, and executing external tools should be done only if unavoidable.</p> <h3>Use installed-directly when possible</h3>
<p>SWUpdate can be enabled for zero-copy (or streaming mode), that is the incoming SWU is analyzed on the fly and it is installed by the associated handler without any temporary copy. If this is not set, SWUpdate creates a temporary copy in <i>$TMPDIR</i> before passing it to the handlers. Note that <i>$TMPDIR</i> generally points to a RAMDISK and storing files there reduces the amount of memory available for the application. It makes sense to disable the flag in case the artifact is a single point of failure. A typical example could be the bootloader (not duplicated on the devices), and if the SWU is corrupted or the connection gets broken, the board is left in a bricked state. It makes sense then to download the whole artifact before installing.</p> <h3>Always enable sha256 verification</h3>
<p>The SWU image is a CPIO archive with CRC (new ASCII format), but the check in CPIO is very weak. Do not trust it, but enable sha256 for each artifact.</p> <h3>Always set the &quot;type&quot; attribute</h3>
<p>SWUpdate sets some default handler if the type is not set. Do not use it, but set explicitly the type (that is, which handler should install the artifact) in <i>sw-description</i>.</p> <h3>Do not rely on install order</h3>
<p>SWUpdate does not require that artifacts are put into the CPIO in a specific order. The exception is <i>sw-description</i>, that must be the first file in a SWU. Avoid dependencies inside the SWU, that is an artifact that can be installed only after another one was installed before. If you really need it, for example if you want to install a file into a filesystem provided as image, disable <i>installed-directy</i> for the file and enable it for the filesystem image.</p> <h3>Do not drop atomicity !</h3>
<p>SWUpdate guarantees atomicity as long as you don't do something that simply breaks it. As example, think about the bootloader's environment. In an <i>sw-description</i>, there is a specific section where the environment can be set, adding / modifying / deleting variables. SWUpdate does not change single variables, but generates the resulting new environment for the supported bootloader and this is written in one shot in a way (for U-Boot / EFIBootguard, not for GRUB) that is power-cut safe. You can of course change the environment in a postinstall script, like in the following way (for U-Boot):</p> 
<pre>fw_setenv var1 val1
fw_setenv var2 val2
fw_setenv var3 val3
fw_setenv var4 val4
fw_setenv var5 val5
</pre>
<p>If a power cut happens during two calls of fw_setenv, the environment is in an intermediate state and this can brick the device.</p> <h3>Plan to have a rescue system</h3>
<p>Even if you have a double-copy setup, something can go wrong. Plan to have a rescue system (swupdate-image in meta-swupdate) and to install it on a separate storage than the main system, if it is possible. This helps when the main storage is corrupted, and the device can be restored in the field without returning it back to the factory. Plan to update the rescue system as well: it is software, too, and its bugs should be fixed, too.</p> <h2>DELTA UPDATE WITH SWUPDATE</h2> <h3>Overview</h3>
<p>The size of update packages is steadily increasing. While once the whole software was just a bunch of megabytes, it is not unusual now that OS and application on devices running Linux as OS reach huge size of Gigabytes.</p>
<p>Several mechanisms can be used to reduce the size of downloaded data. The resulting images can be compressed. However, this is not enough when bandwidth is important and not cheap. It is very common that a device will be upgraded to a version that is similar to the running one but add new features and solves some bugs. Specially in case of just fixes, the new version is pretty much equal as the original one. This asks to find methods to download just the differences with the current software without downloading a full image. In case an update is performed from a known base, we talk about <i>delta updates</i>. In the following chapter some well known algorithms are considered and verified if they can be integrated into SWUpdate. The following criteria are important to find a suitable algorithm:</p> <ul> <li>license must be compatible with GPLv2</li> <li>good performance for smaller downloads, but not necessarily the best one.</li> <li>SWUpdate remains with the concept to deliver one package (SWU), the same independently from the source where the SWU is stored (USB, OTA, etc.)</li> <li>It must comply to SWUpdate's security requirements (signed images, privilege separation, etc.)</li>
</ul>
<p>Specific ad-hoc delta updates mechanisms can be realized when the nature of the updated files is the same. It is always possible with SWUpdate to install single files, but coherency and compatibility with the running software must be guaranteed by the integrator / manufacturer. This is not covered here: the scope is to get an efficient and content unaware <i>delta</i> mechanism, that can upgrade in differential mode two arbitrary images, without any previous knowledge about what they content.</p> <h3>FOSS projects for delta encoding</h3>
<p>There are several algorithms for <i>delta encoding</i>, that is to find the difference between files, generally in binary format. Only algorithms available under a compatible FOSS license (GPLv2) are considered for SWUpdate. One of the goals in SWUpdate is that it should work independently which is the format of the artifacts. Very specialized algorithm and libraries like Google's Courgette used in Chromium will give much better results, but it works on programs (ELF files) and take advantages of the structure of compiled code. In case of OTA update, not only software, but any kind of artifact can be delivered, and this includes configuration data, databases, videos, docs, etc.</p> <h3>librsync &lt;https://librsync.github.io/&gt;</h3>
<p>librsync &lt;https://librsync.github.io/&gt; is an independent implementation for rsync and does not use the rsync protocol. It is well suited to generate offline differential update and it is already integrated into SWUpdate. However, librsync takes the whole artifact and generates a differential image that is applied on the whole image. It gives the best results in terms of reduced size when differences are very small, but the differential output tends to be very large as soon as the differences are meaningful. Differential images created for SWUpdate show that, as soon as the difference larger is, the resulting delta image can even become larger as the original one.</p>
<p>SWUpdate supports <i>librsync</i> as delta encoder via the rdiff handler.</p> <h3>xdelta &lt;http://xdelta.org/&gt;</h3>
<p>xdelta &lt;http://xdelta.org/&gt; uses the VCDIFF algorithm to compute differences between binaries. It is often used to deliver smaller images for CD and DVD. The resulting images are created from an installed image that should be loaded entirely in main memory. For this reason, it does not scale well when the images are becoming larger and it is unsuitable for embedded systems and SWUpdate.</p> <h3>casync &lt;http://0pointer.net/blog/casync-a-tool-for-distributing-file-system-images.html&gt;</h3>
<p>casync &lt;http://0pointer.net/blog/casync-a-tool-for-distributing-file-system-images.html&gt; is, according to his author. a tool for distributing images. It has several interesting aspects that can be helpful with OTA update. Files itself are grouped together in chunks and casync creates a &quot;Chunk storage&quot; where each chunk is stored on a separate file. The chunk storage is part of the delivery, and it must be stored on a server. casync checks if the chunk is already present on the target, and if not download it. If this seems to be what is required, there are some drawbacks if casync should be integrated in SWUpdate:</p> <ul> <li>because of the nature of casync, each chunk is a separate file. This cause a huge number of new connections, because each file is a separate GET on the server. The overhead caused to re-instantiate connection is high on small devices, where SSL connections are also increasing CPU load. There are downloads of hundreds or thousands of small files just to recreate the original metadata file.</li> <li>casync has no authentication and verification and the index (.caidx or .caibx) are not signed. This is known, but casync goals and scopes are outside the ones on embedded devices.</li> <li>it is difficult to deliver a whole chunk storage. The common usage for OTA is to deliver artifacts, and they should be just a few. Thousands of files to be delivered to let casync to compute the new image is not practical for companies: they have a new &quot;firmware&quot; or &quot;software&quot; and they need an easy way to deliver this file (the output from their build system) to the devices. In some cases, they are even not responsible for that, and the firmware is given to another authority that groups all packages from vendors and realizes a sort of OTA service.</li> <li>casync is quite a huge project - even if it was stated that it will be converted into a library, this never happened. This makes difficult to interface to SWUpdate, and using it as external process is a no way in SWUpdate for security reason. It breaks privilege separation, and adds a lot of code that is difficult to maintain.</li>
</ul>
<p>For all these reasons, even if the idea of a chunk storage is good for an OTA updater, casync is not a candidate for SWUpdate. A out-of-the-box solution cannot be found, and it is required to implement an own solution that better suits for SWUpdate.</p> <h3>Zchunk &lt;https://github.com/zchunk/zchunk&gt; - compression format</h3>
<p>zchunk &lt;https://github.com/zchunk/zchunk&gt; seems to combine the usage of a chunk storage without having to deliver it on a server. zchunk is a FOSS project released under BSD by its author &lt;https://www.jdieter.net/posts/2018/05/31/what-is-zchunk/&gt;. The goal of this project is something else: zchunk creates a new compression format that adds the ability to download the differences between new and old file. This matches very well with SWUpdate. A zchunk file contains a header that has metadata for all chunks, and according to the header, it is known which chunks must be downloaded and which ones can be reused. zchunk has utilities to download itself the missing chunks, but it could be just used to find which part of an artifact must be downloading, and SWUpdate can go on with its own way to do this.</p>
<p>One big advantage on this approach is that metadata and compressed chunks are still bound into a single file, that can be built by the buildsystem and delivered as it is used to. The updater needs first the metadata, that is the header in zchunk file, and processes it to detect which chunks need to be downloaded. Each chunk has its own hash, and the chunks already available on the device are verified against the hash to be sure they are not corrupted.</p>
<p>Zchunk supports multiple sha algorithms - to be compatible with SWUpdate, zchunk should be informed to generate sha256 hashes.</p> <h3>Design Delta Update in SWUpdate</h3>
<p>For all reasons stated before, <i>zchunk</i> is chosen as format to deliver delta update in SWUpdate. An artifact can be generated in ZCK format and then the ZCK's header (as described in format &lt;https://github.com/zchunk/zchunk/blob/main/zchunk_format.txt&gt;) can be extracted and added to the SWU. In this way, a ZCK file is signed (and if requested compressed and/or encrypted) as part of the SWU, and loading chunks from an external URL can be verified as well because the corresponding hashes are already verified as part of the header.</p> <h3>Changes in ZCHUNK project</h3>
<p>Zchunk has an API that hides most of its internal, and provides a set of tools for creating and downloading itself a file in ZCK format. Nevertheless, Zchunk relies on hashes for the compressed (ZST) chunks, and it was missing for support for uncompressed data. To combine SWUpdate and zchunk, it is required that a comparison can be done between uncompressed data, because it is unwanted that a device is obliged to compress big amount of data just to perform a comparisons. A short list of changes in the Zchunk project is:</p> <ul> <li>create hashes for uncompressed data and extend format to support it. The header must be extended to include both size and hash of uncompressed data.</li> <li>make the library embedded friendly, that means reports errors in case of failure instead of exiting and find a suitable way to integrate the log output for the caller.</li> <li>allow to use sha256 (already foreseen in zchunk) as this is the only hash type used in SWUpdate.</li> <li>add API to allow an external caller to take itself the decision if a chunk must be downloaded or reused.</li>
</ul>
<p>These changes were merged into Zchunk project - be sure to get a recent version of Zchunk, at least with commit 1b36f8b5e0ecb, that means newer as 1.1.16.</p>
<p>Most of missing features in Zchunk listed in TODO for the project have no relevance here: SWUpdate already verifies the downloaded data, and there is no need to add signatures to Zchunk itself.</p> <h3>Integration in sw-description</h3>
<p>The most important part in a Zchunk file is the header: this contains all metadata and hashes to perform comparisons. The <i>zck</i> tool splits a file in chunks and creates the header. Size of the header are know, and the header itself can be extracted from the ZCK file. The header will be part of sw-description: this is the header for the file that must be installed. Because the header is very small compared to the size of the whole file (quite 1 %), this header can be delivered into the SWU.</p> <h3>Integration in SWUpdate: the delta handler</h3>
<p>The delta handler is responsible to compute the differences and to download the missing parts. It is not responsible to install the artifact, because this breaks the module design in SWUpdate and will constrain to have just one artifact type, for example installing as <i>raw</i> or <i>rawfile</i>. But what about if the artifact should be installed by a different handler, for example UBI, or a custom handler ? The best way is that the delta handler does not install, but it creates the stream itself so that this stream can be passed to another (chained) handler, that is responsible for installing. All current SWUpdate's handlers can be reused: each handler does not know that the artifact is coming with separate chunks and it sees just a stream as before. The delta handler has in short the following duties:</p> <ul> <li>parse and understand the ZCK header</li> <li>create a ZCK header from the file / partition used as source for the comparison</li> <li>detect which chunks are missing and which one must be copied.</li> <li>build a mixer that copies and downloads all chunks and generates a stream for the following handler.</li> <li>detect any error coming form the chained handler.</li>
</ul>
<p>Because the delta handler requires to download more data, it must start a connection to the storage where the original ZCK is stored. This can lead to security issues, because handlers run with high privileges because they write into the hardware. In fact, this breaks <i>privilege separation</i> that is part of SWUpdate design. To avoid this, the delta handler does not download itself. A separate process, that can runs with different userid and groupid, is responsible for this. The handler sends a request to this process with a list of ranges that should be downloaded (see HTTP Range request). The delta handler does not know how the chunks are downloaded, and even if using HTTP Range Request is the most frequent choice, it is open to further implementations. The downloader process prepares the connection and asks the server for ranges. If the server is not able to provide ranges, the update aborts. It is in fact a requirement for delta update that the server storing the ZCK file is able to answer to HTTP Range Request, and there is no fallback to download the full file. An easy IPC is implemented between the delta handler and the downloader process. This allows to exchange messages, and the downloader can inform the handler if any error occurs so that the update can be stopped. The downloader will send a termination message when all chunks will be downloaded. Because the number of missing chunks can be very high, the delta handler must sends and organize several requests to the downloader, and tracking each of them. The downloader is thought as dummy servant: it starts the connection, retrieves HTTP headers and data, and sends them back to the caller. The delta handler is then responsible to parse the answer, and to retrieve the missing chunks from the multipart HTTP body.</p> <h3>Configuration</h3>
<p>The delta handler is configured in the runtime configuration file (swupdate.cfg). The configuration is done in the <i>delta</i> section. See also example/configuration/swupdate.cfg for details.</p>
<p>API key authentication can be setup by providing <b>api_key_header</b> and <b>api_key</b> in the configuration file. <b>api_key_header</b> is the header name that is used to send the <b>api_key</b>. <b>api_key</b> is the value that is sent in the header.</p> <h3>Creation of ZCK Header and ZCK file for SWUpdate</h3>
<p>Zchunk supports more SHA algorithms and it sets as default SHA512/128. This is not compatible with SWUpdate that just support SHA256. Be sure to generate header and chunks with SHA256 support. You have to enable the generation of hashes for uncompressed chunk, too. A possible usage of the tool is:</p> 
<pre>zck --output &lt;output file&gt; -u --chunk-hash-type sha256 &lt;artifact, like rootfs&gt;
</pre>
<p>The output is the ZCK file with all chunks. This file should be put on a Webserver accessible to the target, and that supports Range Request (RFC 7233). All modern Webserver support it.</p>
<p>The SWU must just contain the header. This can be easy extracted from the ZCK file with:</p> 
<pre>HSIZE=`zck_read_header -v &lt;ZCK file&gt; | grep &quot;Header size&quot; | cut -d':' -f2`
dd if=&lt;ZCK FILE&gt; of=&lt;ZCK HEADER file&gt; bs=1 count=$((HSIZE))
</pre>
<h3>Using ZCK tools to foresee download size</h3>
<p>There are tools that can be used at build time to know how many chunks should be downloaded when a device is upgrading from a known version. You can use <i>zck_cmp_uncomp</i> from the test directory:</p> 
<pre>../build/test/zck_cmp_uncomp --verbose &lt;uncompressed old version file&gt; &lt;ZCK file&gt;
</pre>
<p>This prints a list with all chunks, marking them with SRC if they are the same in the old version and they should not retrieved and with DST if they are new and must be downloaded. The tool show at the end a summary with the total number of bytes of the new release (uncompressed) and how many bytes must be downloaded for the upgrade. Please remember that these value are just payload. SWUpdate reports a summary, too, but it takes into account also the HTTP overhead (headers, etc.), so that values are not the same and the ones from SWUpdate are slightly bigger.</p> <h2>SWUPDATE-CLIENT</h2>
<p>swupdate-client is a small tool that sends a SWU image to a running instance of SWUpdate. It can be used if the update package (SWU) is downloaded by another application external to SWUpdate. It is an example how to use the IPC to forward an image to SWUpdate.</p> <h3>SYNOPSIS</h3>
<p>swupdate-client [OPTIONS] &lt;image.swu to be installed&gt;...</p> <h3>DESCRIPTION</h3> <dl> 
<dt><b>-h</b></dt> 
<dd>print help and exit</dd> 
<dt><b>-d</b></dt> 
<dd>ask the server to only perform a dry-run</dd> 
<dt><b>-e</b></dt> 
<dd>&lt;software&gt;,&lt;mode&gt; select software image set and source (for example: stable,main)</dd> 
<dt><b>-s</b></dt> 
<dd>path to SWUpdate's IPC socket</dd> 
<dt><b>-g</b></dt> 
<dd>path to SWUpdate's progress socket</dd> 
<dt><b>-q</b></dt> 
<dd>go quiet, resets verbosity</dd> 
<dt><b>-v</b></dt> 
<dd>go verbose, essentially print upgrade status messages from server</dd> 
<dt><b>-p</b></dt> 
<dd>ask the server to run post-update commands if upgrade succeeds</dd>
</dl><h2>SWUPDATE-PROGRESS</h2>
<p>swupdate-progress tries to connect to a running instance of SWUpdate to get the status of a running update.</p> <h3>SYNOPSIS</h3>
<p>swupdate-progress [option]</p> <h3>DESCRIPTION</h3>
<p>swupdate-progress is an example how to connect to SWUpdate via the progress interface. It shows on stdout a simple bar with the percent indication of the current update and reports the result of the update. It can optionally drive &quot;psplash&quot; or execute a script after an update.</p> <dl> 
<dt><b>-c</b></dt> 
<dd>Use colors to show results on stdout</dd> 
<dt><b>-e</b></dt> 
<dd>Command to be execute after an update</dd> 
<dt><b>-p</b></dt> 
<dd>send percentage to psplash</dd> 
<dt><b>-r</b></dt> 
<dd>optionally reboot the target after a successful update</dd> 
<dt><b>-s</b></dt> 
<dd>path to progress IPC socket in case the default is not taken</dd> 
<dt><b>-w</b></dt> 
<dd>waits for a SWUpdate connection instead of exit with error</dd> 
<dt><b>-q</b></dt> 
<dd>don't print progress bar</dd> 
<dt><b>-h</b></dt> 
<dd>print a help</dd>
</dl><h2>SWUPDATE-IPC</h2>
<p>swupdate-ipc sends a specific command to SWUpdate. The following commands are enabled:</p> <h3>aes</h3>
<p>send a new aes key to SWUpdate</p> <h3>setversion</h3>
<p>sends a range of versions that can be accepted.</p> <h3>gethawkbit</h3>
<p>return status of the connection to Hawkbit.</p> <h3>sendtohawkbit</h3>
<p>send data to the Hawkbit Server. A typical use case is acknowledgement for activation by an application or operator after a new software has been installed. The tool can forward the result for the activation to the hawkBit server.</p> <h3>sysrestart</h3>
<p>send a restart command after a network update</p> <h3>SYNOPSIS</h3>
<p>swupdate-ipc &lt;cmd&gt; [option]</p>
<p>Where cmd is one of the listed above.</p> <h3>DESCRIPTION</h3> <dl> 
<dt><b>aes &lt;key&gt; &lt;ivt&gt;</b></dt> 
<dd>AES key to be used for decryption</dd> 
<dt><b>setversion &lt;min&gt; &lt;max&gt; &lt;current&gt;</b></dt> 
<dd>configure the accepted range of versions</dd> 
<dt><b>hawkbitcfg</b></dt> 
<dd>configuration for Hawkbit Module</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>help</dd> 
<dt><b>-p</b></dt> 
<dd>allows one to set the polling time (in seconds)</dd> 
<dt><b>-e</b></dt> 
<dd>enable suricatta mode</dd> 
<dt><b>-d</b></dt> 
<dd>disable suricatta mode</dd>
</dl><dl> 
<dt><b>swupdate-sendtohawkbit &lt;action id&gt; &lt;status&gt; &lt;finished&gt; &lt;execution&gt; &lt;detail 1&gt; &lt;detail 2&gt; ..</b></dt> 
<dd>Send Acknowledge to Hawkbit server after an update if SWUpdate is set to wait for.</dd> 
<dt><b>sysrestart</b></dt> 
<dd>Used with SWU handler, allow one to perform a network restart</dd>
</dl><dl> 
<dt><b>-r</b></dt> 
<dd>optionally reboot the target after a successful update</dd> 
<dt><b>-w</b></dt> 
<dd>waits for a SWUpdate connection instead of exit with error</dd> 
<dt><b>-s</b><i> &lt;path&gt;</i></dt> 
<dd>path to progress IPC socket</dd>
</dl><h2>HELP AND SUPPORT</h2> <h3>Mailing List</h3>
<p>There is a mailing list for this project:</p> <p>&lt;swupdate@googlegroups.com&gt;</p><p>Issue related to the project or to the documentation are discussed here.</p> <h3>Workshop and SWUpdate integration in project</h3>
<p>For quick integration of SWUpdate in your project, you could be interested in the Training &lt;https://swupdate.org/services&gt;</p> <h3>Commercial support and board integration</h3>
<p>Please check for <i>services &lt;https://swupdate.org/services&gt;</i> if you need professional support or you need help to get SWUpdate on your device.</p> <h3>Talks about SWUpdate</h3> <ul> <li>Software Update in Embedded Systems by Stefano Babic &lt;https://elinux.org/images/1/19/Babic--software_update_in_embedded_systems.pdf&gt;</li> <li>Updating Embedded Linux devices in field by Chris Simmonds &lt;http://de.slideshare.net/chrissimmonds/linux-fieldupdate2015&gt;</li> <li>OpenEmbedded in the Real World by Scott Murray &lt;https://elinux.org/images/7/74/Murray.pdf&gt;</li> <li>[RFC] Device-side support for software update in AGL by Matt Porter &lt;https://drive.google.com/file/d/0B3kuwwmcn4bONFpUQTV1M0NyT1U/view?pli=1&amp;resourcekey=0-QLiM83kau9yRUQGdbJHvIA&gt;</li> <li>Open Source secure software updates for Linux-based IVI systems by Arthur Taylor &lt;https://events.static.linuxfound.org/sites/events/files/slides/Open%20Source%20secure%20software%20updates%20for%20Linux-based%20IVI%20systems.pdf&gt;</li> <li>How do you update your embedded Linux devices? by Daniel Sangorrin / Keijiro Yano &lt;https://events.static.linuxfound.org/sites/events/files/slides/linuxcon-japan-2016-softwre-updates-sangorrin.pdf&gt;</li> <li>Comparison of Linux Software Update Technologies by Matt Porter &lt;https://elinux.org/images/3/31/Comparison_of_Linux_Software_Update_Technologies.pdf&gt;</li> <li>Software update for IoT: the current state of play by Chris Simmonds, ELCE 2016, Slides &lt;http://de.slideshare.net/chrissimmonds/software-update-for-iot-the-current-state-of-play&gt;, Video &lt;https://youtu.be/GZGnBK2NycI?list=PLbzoR-pLrL6pRFP6SOywVJWdEHlmQE51q&gt;</li> <li>OSS Remote Firmware Updates for IoT-like Projects by Silvano Cirujano Cuesta, ELCE 2016, Slides ELCE 2016 &lt;https://elinux.org/images/1/11/OSS_Remote_Firmware_Updates_for_IoT-like_Projects.pdf&gt;, Video ELCE 2016 &lt;https://youtu.be/vVS-ZRNE0Lc?list=PLbzoR-pLrL6pRFP6SOywVJWdEHlmQE51q&gt;</li> <li>System Upgrade with SWUpdate by Gabriel Huau, ELC 2017, Slides ELC 2017 &lt;http://events17.linuxfoundation.org/sites/events/files/slides/ELC2017_SWUpdate.pdf&gt;, Video ELC 2017 &lt;https://www.youtube.com/watch?v=ePRTTfGJUI4&amp;t=16s&gt;</li> <li>BoF: Secure OTA Collaboration, by Ricardo Salveti and Alan Bennett, ELCE 2017 &lt;https://elinux.org/images/0/0c/BoF_secure_ota_linux.pdf&gt;</li> <li>Orchestrated Android-Style System Upgrades for Embedded Linux by Diego Rondini, ELCE 2017, Slides Android-Style &lt;https://www.elinux.org/images/6/6d/UF_-_ELCE_2017_Presentation.pdf&gt;, Video Android-Style &lt;https://www.youtube.com/watch?v=Za21QFJGvJ0&gt;</li> <li>Updating an Embedded System with SWUpdate Framework by Stefano Babic, ELCE 2017, Slides ELCE 2017 &lt;http://events17.linuxfoundation.org/sites/events/files/slides/SWUpdateELCE2017.pdf&gt;, Video ELCE 2017 &lt;https://www.youtube.com/watch?v=6sKLH95g4Do&gt;</li> <li>Upgrading buildroot based devices with SWUpdate by Angelo Compagnucci, LinuxLab 2018, Slides LinuxLab 2018 &lt;https://www.slideshare.net/linuxlab_conf/angelo-compagnucci-upgrading-buildroot-based-devices-with-swupdate&gt;, Video LinuxLab 2018 &lt;https://www.youtube.com/watch?v=8vv5Xf6dBKE&gt;,</li> <li>Evolution of (OTA) Update in the IoT world by Stefano Babic, ELC 2019, Slides ELC 2019 &lt;https://www.slideshare.net/StefanoBabic/evolution-of-otaupdateintheiotworld&gt;, Video ELC 2019 &lt;https://www.youtube.com/watch?v=WZHO18EhD7Y&gt;,</li> <li>Introduction of CIP Software Updates Working Group by Akihiro Suzuki, CIP Mini Summit 2019, Slides CIP 2019 &lt;https://wiki.linuxfoundation.org/_media/civilinfrastructureplatform/cipconferences/sw_updates_wg_mini-summit.pdf&gt;,</li> <li>There is No Store For Self-Driving Car Parts by Stephen Segal and Matt Fornero (Cruise LLC), ELC 2020, Slides Cruise ELC 2020 &lt;https://static.sched.com/hosted_files/ossna2020/56/No_Store_for_AV_Parts_ELC_NA_2020.pdf&gt;, Video Cruise &lt;https://www.youtube.com/watch?v=PSq13Kv4Qk4&gt;</li> <li>Secure Boot and Over-the-Air Updates - That's simple, no ? by Jan Kiszka (Siemens AG), ELC 2020, Slides Secure OTA ELC 2020 &lt;https://static.sched.com/hosted_files/ossna2020/17/Secure-OTA-Updates_elc-na-2020.pdf&gt;, Video Secure OTA &lt;https://www.youtube.com/watch?v=vfYSP4qIJP0&amp;t=1647s&gt;</li> <li>Diving into SWUpdate: adding new platform support with Yocto/OE! by Pierre-Jean Texier, LiveEmbedded 2020, Slides Diving into SWUpdate &lt;https://de.slideshare.net/PierrejeanTexier/diving-into-swupdate-adding-new-platform-support-in-30minutes-with-yoctooe&gt;, Video Diving into SWUpdate &lt;https://www.youtube.com/watch?v=TK10pNb_mzw&gt;</li> <li>Implementing UEFI-based Secure Boot + OTA Update for Embedded ARM Devices by Jan Kiszka &amp; Christian Storm, ELCE 2022 Slides Implementing UEFI Secure Boot + OTA Update &lt;https://https://elinux.org/images/4/42/ELCE2022-UEFISecureBootOTAUpdatesOnARM.pdf&gt;, Video Implementing UEFI-based Secure Boot + OTA Update for Embedded ARM Devices &lt;https://www.youtube.com/watch?v=H_dBnwkTAbw&gt;</li> <li>Delta OTA Update with SWUpdate by Stefano Babic, ELCE 2022 Slides Delta OTA Update with SWUpdate &lt;https://elinux.org/images/9/98/Delta_OTA_Update_with_SWUpdate_-_ELCE_2022.pdf&gt;, Video Delta OTA Update with SWUpdate &lt;https://www.youtube.com/watch?v=noURP22fJhs&gt;</li> <li>Ligthning Talk: SWUpdate Over CAN Bus - Can it ? by Stefano Babic, EOSS 2023 Video SWUpdate Over CAN Bus &lt;https://www.youtube.com/watch?v=OU7MuX2sPUU&amp;t=59s&gt;</li> <li>Best Practices with SWUpdate by Stefano Babic, Embedded Recipes 2023 Slides Best Practices with SWUpdate &lt;https://drive.google.com/file/d/1pbMtFH6IkztpsgvL6GJ54Fs7hPu7tPBf/view?usp=drive_link&gt;, Video Best Practices with SWUpdate &lt;https://www.youtube.com/watch?v=SXzfDa8HEss&amp;list=PLwnbCeeZfQ_Mi7gjUpLZxXGOcEBS_K8kH&amp;index=7&amp;pp=iAQB&gt;</li> <li>Delta Updates: Making Updates Leaner by Felix Moessbauer &amp; Jan Kiszka, Siemens AG, Embedded Open Source Summit 2024 Slides Delta Updates: Making Updates Leaner &lt;https://static.sched.com/hosted_files/eoss24/26/2024_EOSS_CIP_delta_updates.pdf&gt;, Video Delta Updates: Making Updates Leaner &lt;https://www.youtube.com/watch?v=1rzf7tE-cKY&gt;</li>
</ul>
<h3>Useful references</h3> <ul> <li>Boundary Devices, Using SWUpdate to upgrade your system &lt;https://boundarydevices.com/using-swupdate-upgrade-system&gt;</li> <li>Présentation de Software Update (French) &lt;http://www.linuxembedded.fr/2016/09/presentation-de-software-update&gt;</li> <li>Easy OS upgrades with SWUpdate &lt;http://warpx.io/blog/tutorial/easy-os-upgrades-swupdate&gt;</li> <li>SWUpdate for feature-rich IoT applications &lt;https://3mdeb.com/app-dev/swupdate-for-feature-rich-iot-applications/&gt;</li> <li>Implement swupdate - replacing opkg based updating, VictronEnergy &lt;https://github.com/victronenergy/venus/issues/27&gt;</li> <li>Variscite, SWUpdate &lt;http://www.variwiki.com/index.php?title=SWUpdate_Guide&gt;</li> <li>Updating Embedded Linux Devices: SWUpdate &lt;http://mkrak.org/2018/01/26/updating-embedded-linux-devices-part2/&gt;</li> <li>Building a Linux system for the STM32MP1: remote firmware updates, Bootlin &lt;https://bootlin.com/blog/tag/swupdate/&gt;</li>
</ul>
<h2>CONTRIBUTING TO SWUPDATE</h2>
<p>Contributions are welcome ! Please follow the following guideline for contributions.</p> <h3>Contribution Checklist</h3>
<p>These are mostly general recommendations and are common practice in a lot of FOSS projects.</p> <ul> <li>use git to manage your changes [<i>recommended</i>]</li> <li>follow as much as possible kernel codestyle [<i>recommended</i>] Nevertheless, some rules are not so strict as in kernel. The maximum line length can be extended over 80 chars if this increase code readability.</li> <li>add the required copyright header to each new file introduced [<b>required</b>]</li> <li></li>
</ul> <dl> 
<dt>add signed-off to all patches [<b>required</b>]</dt> 

</dl> <ul> <li>to certify the &quot;Developer's Certificate of Origin&quot;, see below</li> <li>check with your employer when not working on your own!</li>
</ul>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>add version number for your patches if follow-up versions are requested [<i>recommended</i>]</b></dt> 

</dl> <ul> <li>Add a &quot;Change from Vx&quot; description under the commit message to take track of the history of the patch.</li> <li>It is suggested to use excellent &quot;patman&quot; tool to manage patches series. This is part of U-Boot's project (tools/patman), but it can be used in other projects, too.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>check that your patches do not break build [<b>required</b>]</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>There is a set of configuration files in the <i>configs/</i> directory. Please run a build for all files in the directory to ensure that SWUpdate is still buildable from configurations different as yours.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt>post patches to mailing list [<b>required</b>]</dt> 

</dl> <ul> <li>use <i>git format-patch</i> to generate your patches.</li> <li>use <i>git send-email</i> if possible. This avoid corruptions due to the mailers</li> <li>add a prefix [meta-swupdate] if patches are intended to the Yocto's meta layer.</li> <li>send patches inline, do not append them</li> <li>no HTML emails!</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>do not use github Pull Request. github facilities are not used for this project. The review is done in a single place : the Mailing List. PR from github are ignored.</dd>
</dl><p>Patches are tracked by patchwork (see &lt;http://jk.ozlabs.org/projects/patchwork/&gt;). You can see the status of your patches at &lt;http://patchwork.ozlabs.org/project/swupdate/list&gt;.</p> <h3>Developer's Certificate of Origin 1.1</h3>
<p>When signing-off a patch for this project like this</p> <p>Signed-off-by: Random J Developer &lt;&lt;random@developer.example.org&gt;&gt;</p><p>using your real name (no pseudonyms or anonymous contributions), you declare the following:</p> <p>By making a contribution to this project, I certify that:</p> <dl> 
<dt>a.</dt> 
<dd>The contribution was created in whole or in part by me and I have the right to submit it under the open source license indicated in the file; or</dd> 
<dt>b.</dt> 
<dd>The contribution is based upon previous work that, to the best of my knowledge, is covered under an appropriate open source license and I have the right under that license to submit that work with modifications, whether created in whole or in part by me, under the same open source license (unless I am permitted to submit under a different license), as indicated in the file; or</dd> 
<dt>c.</dt> 
<dd>The contribution was provided directly to me by some other person who certified (a), (b) or (c) and I have not modified it.</dd> 
<dt>d.</dt> 
<dd>I understand and agree that this project and the contribution are public and that a record of the contribution (including all personal information I submit with it, including my sign-off) is maintained indefinitely and may be redistributed consistent with this project or the open source license(s) involved.</dd>
</dl>
<h2>PROPOSALS TO IMPROVE SWUPDATE</h2>
<p>Please take into account that most of the items here are <i>proposals</i>. I get some ideas talking with customers, some ideas are my own thoughts. There is no plan when these features will be implemented - this depends if there will be contribution to the project in terms of patches or financial contributions to develop a feature.</p>
<p>Each item listed here contains a status and if the feature is already planned or I am looking for sponsor to implement it. This should avoid double work and make more transparent what is going on with the project.</p>
<p>If you have further ideas about the project, just send your proposal to the Mailing List or post a patch for this document.</p>
<p>Thanks again to all companies that have supported my work up now and to everybody who has contributed to the project, let me bring SWUpdate to the current status !</p> <h3>Legende</h3> <h3>Feature's status</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Wait</td> <td>No activity is planned, just proposal</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Design</td> <td>Design / Concept is done</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Planned</td> <td>Feature will be implemented soon</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">WIP</td> <td>Feature is current to be implemented and will be posted</td> </tr> <tr> <td style="border-right-style: solid;">Running</td> <td>Implemented</td> </tr>
</table> <h3>Request for Support</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">None</td> <td>No sponsoring required</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Sponsor</td> <td>Looking for sponsors to finance the feature</td> </tr> <tr> <td style="border-right-style: solid;">Planned</td> <td>Feature is already sponsored</td> </tr>
</table> <h3>Priority</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Low</td> <td>Probably just an idea, feedback from community asked</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Medium</td> <td>Not critical, but nice feature to have</td> </tr> <tr> <td style="border-right-style: solid;">High</td> <td>Critical feature, it should be implemented soon</td> </tr>
</table> <h3>Main goal</h3>
<p>First goal is to reach a quite big audience, making SWUpdate suitable for a large number of products. This will help to build a community around the project itself.</p> <ul> <li>Status : Running</li> <li>Request for Support : None</li>
</ul><h3>Core features</h3> <h3>Support for OpenWRT</h3>
<p>OpenWRT is used on many routers and has its own way for updating that is not power-cut safe.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Low</li>
</ul><h3>Software-Software compatibility</h3>
<p>SWUpdate has from the early stage a hardware to software compatibility check. In case software is split in several components (like OS and application), it is desirable to have a sort of software compatibility check. For example, SWUpdate verifies if a component (like an application) is compatible with a runningOS and reject the update in case of mismatch.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Support files bigger than 4GB</h3>
<p>SWUpdate currently uses CPIO to pack updates in the 'newc' and 'crc' formats. These formats limit single files to 4GB - 1byte in size, which could become a problem as update size grows.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><h3>Fetcher and interfaces</h3> <h3>Selective downloading</h3>
<p>SWUpdate starts to fetch the whole SWU and process it until an error is found. There are some requests to have a selective downloading, that means SWUpdate will load just the chunks are needed and not the whole SWU. An example for this use case is in case a single SWU contains software for multiple devices, and each of them needs a subset of the whole SWU. Like the delta handler, SWUpdate knows from sw-description which artifacts are to be installed, and reading the stream could decide to skip unnecessary components.</p>
<p>Note: this feature is not the same than delta update, but most users are happier with delta update. This feature request will be removed in next release if there won't be interest.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Low</li>
</ul><h3>Tools and utilities</h3> <h3>Single tool to create SWU</h3>
<p>SWUGenerator is a separate project that helps to create SWUs. It is used on not OE projects. In OE, the SWU is created using code in meta-swupdate. This leads to a duplication of code with higher effort to maintain.</p>
<p>Even if it was tried to have the same features, there are some important differences:</p> <ul> <li>SWUGenerator is able to full understand a sw-description written in libconfig language and to rewrite it. This means it is not yet possible to write sw-description using JSON if SWUGenerator is planned. However, it is possible to split sw-description in small files (for example for the embedded Lua code), and SWUGenerator is able to write the final sw-description combined all include files.</li> <li>meta-swupdate is just able to replace variables known by bitbake, but it has no semantic knowledge. It is not possible to use @include directive, but it is possible to use JSON as language.</li>
</ul><p>The logical step will be to use a single tool (SWUGenerator), and let meta-swupdate to use it. To do this, SWUGenerator should be enhanced to understand and write sw-description in JSON, too.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Further enhancement to SWUGenerator</h3>
<p>SWUGenerator is thought to support multiple subcommands, but it currently supports just &quot;create&quot;. It is thinkable, even if this can be done with other tools, to implement further commands like:</p> <ul> <li>extract: take a SWU and extracts all artifacts in a directory</li> <li>verify: just verify if the SWU is correctly signed.</li>
</ul><p>SWUGenerator does not yet support all features present in meta-swupdate. As replacement for meta-swupdate and the wish to have just one tool, SWUGenerator should align itself with meta-swupdate. It will be then possible to drop most of code from meta-swupdate's classes, and replace with the single call to SWUGenerator.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Enhance &quot;Custom&quot; &quot;signing</h3>
<p>The custom signing implementation should provide a way to also receive the sw_desc_sig and sw_desc parameters via command line.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>swupdate-progress start up</h3>
<p>On SystemV (and compatible) systems, swupdate-progress is started from swupdate.sh via exec. This is not the right solution and was discussed on the Mailing List.</p>
<p>The agreed solution is to create an own startup script for swupdate-progress, and let run it after SWUpdate is started. This is more generic and let also to identify if swupdate-progress should be installed or not.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Not required</li> <li>Priority : Low</li>
</ul><h3>Lua</h3> <ul> <li>Improve documentation / add examples.</li> <li>Store in SWUpdate's repo Lua libraries and common functions to be reused by projects.</li>
</ul><ul> <li>Status : Running</li> <li>Request for Support : None</li> <li>Priority : Medium</li>
</ul><h3>Handlers:</h3> <h3>New Handlers</h3>
<p>Users develop own custom handlers - I just enforce and encourage everyone to send them and discuss how to integrate custom handler in mainline.</p> <dl> 
<dt><b>Some ideas for new handlers:</b></dt> 

</dl> <ul> <li>FPGA updater for FPGA with Flash</li> <li>Package handler to install packages (ipk, deb) Packages can be inserted into the SWU and the atomicity is guaranteed by SWUpdate.</li> <li>Lua handlers should be added if possible to the project to show how to solve custom install.</li>
</ul>
<ul> <li>Status : Running</li> <li>Request for Support : None</li> <li>Priority : Low</li>
</ul><h3>Internal Webserver</h3>
<p>SWUpdate make usage of the project &quot;mongoose&quot; as internal Webserver. It fits all requirements and allows to stream a SWU without temporary copy. However, upgrading the Webserver code requires to adjust the interface and code. It will be nice to have further implementation of the Webserver, and/or to open to Webserver that allows streaming.</p>
<p>Reported from ML there is this place for enhancement:</p> <dl> 
<dt>•</dt> 
<dd>use Mongoose as library</dd>
</dl><ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Security / Crypto engines</h3> <dl> 
<dt>•</dt> 
<dd>Support for encrypted Delta Update: <p>Remote ZCK files are not encrypted because a chunk difference is evaluated. A mechanism can be implemented to encrypt chunks as well.</p> </dd>
</dl><ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><dl> 
<dt>•</dt> 
<dd>add more algorithms for decryption and not only AES-CBC</dd>
</dl><ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><dl> 
<dt>•</dt> 
<dd>Support for TPM2 / HSM to store secrets.</dd>
</dl><ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><dl> 
<dt>•</dt> 
<dd>Support for Linux Trusted Keys <p>Linux Kernel has introduced &quot;trusted keys&quot; and the keys are never exposed to User Space. Currently, SWUpdate reads keys at the start up from files.</p> </dd>
</dl><ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><h3>Back-end support (suricatta mode)</h3> <h3>Back-end: responsiveness for IPC</h3>
<p>Suricatta is implemented as process that launches functions for the selected module. This means that the IPC does not answer if Suricatta is doing something, specially if it is downloading and upgrading the system. This can be enhanced adding a separate thread for IPC and of course all required synchronization with the main modules.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Back-end: check before installing</h3>
<p>In some cases (for example, where bandwidth is important), it is better to check if an update must be installed instead of installing and performs checks later. If SWUpdate provides a way to inform a checker if an update can be accepted before downloading, a download is only done when it is really necessary.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Back-end: hawkBit Offline support</h3>
<p>There are several discussions on hawkBit's ML about how to synchronize an offline update (done locally or via the internal Web-server) with the hawkBit's server. Currently, hawkBit thinks to be the only one deploying software. hawkBit DDI API should be extended, and afterwards changes must be implemented in SWUpdate.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Low</li>
</ul><h3>Back-end: support for generic down-loader</h3>
<p>SWUpdate in down-loader mode works as one-shot: it simply try to download a SWU from a URL. For simple applications, it could be moved into <i>suricatta</i> to detect if a new version is available before downloading and installing.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Back-end: further connectors</h3>
<p>Further connectors could be implemented. The structure in SWUpdate is modular, and allows to write new connectors, even in Lua. New connectors could be added if there are requests in this direction.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Low</li>
</ul><h3>Test and Continuous Integration</h3>
<p>The number of configurations and features in SWUpdate is steadily increasing and it becomes urgent to find a way to test all incoming patch to fix regression issues. One step in this direction is the support for Travis build - a set of configuration files is stored with the project and should help to find fast breakages in the build. More in this direction must be done to perform test on targets. A suitable test framework should be found. Scope is to have a &quot;SWUpdate factory&quot; where patches are fast integrated and tested on real hardware.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><h3>Bootloader interface</h3>
<p>SWUpdate has several interfaces to bootloader, but support for handling UEFI variables is still missing. It is required to set UEFI variable exactly as done for other bootloader (like U-Boot) via sw-description. Lua code can profit, too, becaause variables can be retrieved using the &quot;get&quot; function.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : High</li>
</ul><h3>Binding to languages</h3>
<p>libswupdate allows to write an application that can control SWUpdate's behavior and be informed about a running update. There are bindings for C/C++, Lua and nodejs (just progress).</p>
<p>Applications can be written in other languages, and binding to Python and Rust can be implemented, too.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Low</li>
</ul><h3>IPC / Daemon control</h3> <h3>Use a JSON interface to exchange IPC messeges.</h3>
<p>Instead of using binary message, use JSON to exchange messages between a client and SWUpdate. This makes adding new binding very easy, and often not necessary.</p> <ul> <li>Status: Wait</li> <li>Request for Support : Sponsor</li> <li>Priority : Medium</li>
</ul><h3>Documentation</h3>
<p>Documentation is a central point in SWUpdate - maintaining it up to date is a must in this project. Help from any user fixing wrong sentence, bad english, adding missing topics is high appreciated.</p> <ul> <li>Status : Running</li> <li>Request for Support : None</li>
</ul><h3>Already completed and mainlined</h3>
<p>Following items were already implemented and are supported in mainlined - thanks for whom sponsored them.</p> <h3>Support for BTRFS snapshot</h3>
<p>BTRFS supports subvolume and delta backup for volumes - supporting subvolumes is a way to move the delta approach to filesystems, while SWUpdate should apply the deltas generated by BTRFS utilities.</p> <dl> 
<dt>•</dt> 
<dd>Status: since 2024.12</dd>
</dl><h3>Parser</h3>
<p>SWUpdate supports two parsers : libconfig and JSON. It would be nice if tools can be used to convert from one format to the other one. Currently, due to some specialties in libconfig, a manual conversion is still required.</p> <dl> 
<dt>•</dt> 
<dd>Status: since 2024.12</dd>
</dl><h3>Support for different Update Types</h3>
<p>Update can be split and group in several components. If updating everything in one shot is the preferred method, there are use case where different updates are provided, for example OS and Application updates, and different SWU are generated. SWUpdate does not recognize which is the type of the update, and uses global rules to check the version. The feature here is thought to introduce update-types, and a set of per type setup (min / max version, downgrading options,..) that are be used if the update of that type is recognized. Types are not limited to a selected list, but they can be free set inside swupdate.cfg. A flag can require that the update-type is mandatory, and SWUpdate will always check if the type is one of the supported.</p> <ul> <li>Status: since 2025.05+</li> <li>Sponsored by iris-GmbH infrared &amp; intelligent sensors</li>
</ul><h3>Handlers installable as plugin at runtime</h3>
<p>The project supports Lua as script language for pre- and postinstall script. It will be easy to add a way for installing a handler at run-time written in Lua, allowing to expand SWUpdate to the cases not covered in the design phase of a product.</p>
<p>Of course, this issue is related to the security features: it must be ensured that only verified handlers can be added to the system to avoid that malware can get the control of the target.</p>
<p>Current release supports verified images. That means that a handler written in Lua could be now be part of the compound image, because a unauthenticated handler cannot run.</p> <dl> 
<dt>•</dt> 
<dd>Status : since 2024.05</dd>
</dl><h3>Security subsystem and support multiple engines</h3>
<p>Rework support for crypto engine - let possible to load multiple libraries at the same time. Currently, there is support for openSSL, WolfSSL and mbedTLS. However, WolfSSL are missing together. There should be a way to select one or more libraries and independently the algorithms that SWUpdate should support. Some hacks are currently built to avoid conflicts (pkcs#7 and CMS are the same thing, but supported by different libraries), and they should be solved.</p> <ul> <li>Status: after 2025.05</li> <li>Sponsored by iris-GmbH infrared &amp; intelligent sensors</li>
</ul><h3>Support for asymmetric decryption</h3>
<p>It makes no sense to encrypt big artifacts with an asymettric key, but asymetric decription is realized by encrypting sw-description multiple times with a per-device (public) certificate.</p>
<p>This allows to reach two main goal:</p> <ul> <li>revocation list: if a device is compromised, next update won't contain the device.</li> <li>dynamic / autometic deployment of the AES symmetric key: because sw-description is encrypted, the AES key can be part of sw-description and only devices with a valid certificate can retrieve it.</li>
</ul><ul> <li>Status: since 2026.xx</li> <li>Sponsored by iris-GmbH infrared &amp; intelligent sensors</li>
</ul><h3>Backend: hawkBit support for Delta Update</h3>
<p>Delta Update requires two or more files:</p> <ul> <li>the SWU</li> <li>one file &quot;.zck&quot; for each artifact that is upgraded via delta handler.</li>
</ul><p>The .zck must be uploaded somewhere and the URL is defined inside sw-description, that is then signed. This causes a chicken-egg issue, because the buzild cannot be completed with hawkBit until the &quot;.zck&quot; files are not uploaded. In fact, hawkBit assigns to each Software Module an &quot;id&quot; that is unknown at the moment of the build.</p>
<p>It is required to implement a mechanism that let suricatta to inform the core about URLs passed by the hawkBit server, and they can override the URL set inside sw-description. This lets the URL for ZCK unknown during the build and it will be detected at runtime.</p>
<p>The authentication to the hawkBit Server does not work in case of delta. In fact, authentication is performed by the backend connector, but the download of .zck files is done by a different process (&quot;downloader&quot;) that don't use the setup from suricatta.</p> <ul> <li>Status: since 2026.xx</li> <li>Sponsored by Orica Digital Solutions</li>
</ul><h3>SWUGenerator sign command</h3> <dl> 
<dt>•</dt> 
<dd>sign: take a SWU and resign with a new key. This is useful when it is required to install a new Software, but the certificate or the key on the device is older and rejects the installation.</dd>
</dl><p>since version 0.6</p> <h2>DOCUMENTATION FOR PREVIOUS RELEASES</h2> <ul> <li>2025.12 &lt;./2025.12/index.html&gt;</li> <li>2025.05 &lt;./2025.05/index.html&gt;</li> <li>2024.12 &lt;./2024.12/index.html&gt;</li> <li>2024.05 &lt;./2024.05/index.html&gt;</li> <li>2023.12 &lt;./2023.12/index.html&gt;</li> <li>2023.05 &lt;./2023.05/index.html&gt;</li> <li>2022.12 &lt;./2022.12/index.html&gt;</li> <li>2022.05 &lt;./2022.05/index.html&gt;</li> <li>2021.11 &lt;./2021.11/index.html&gt;</li> <li>2021.04 &lt;./2021.04/index.html&gt;</li> <li>2020.11 &lt;./2020.11/index.html&gt;</li> <li>2020.04 &lt;./2020.04/index.html&gt;</li> <li>2019.11 &lt;./2019.11/index.html&gt;</li> <li>2019.04 &lt;./2019.04/index.html&gt;</li> <li>2018.11 &lt;./2018.11/index.html&gt;</li>
</ul><h2>INDICES AND TABLES</h2> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Stefano Babic</p> <h2>Copyright</h2>
<p>2013-2026, Stefano Babic</p>
