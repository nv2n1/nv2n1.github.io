---
title: "nand(4)"
name: "nand"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nand/"
description: "nand – NAND Flash framework"
---

<p><code>nand</code> – NAND Flash framework</p> <h2>SYNOPSIS</h2>
<pre><code>device nand</code></pre><h2>DESCRIPTION</h2>
<p>The FreeBSD <code>nand</code> framework consists of a set of interfaces that aim to provide an extensible, object oriented environment for NAND controllers and NAND Flash memory chips from various hardware vendors, and to allow for uniform and flexible management of the NAND devices. It comprises of the following major components:</p>
<ul> <li>NAND Flash controller (NFC) interface. <p>Defines methods which allow to send commands as well as send/receive data between the controller and a NAND chip. Back-end drivers for specific NAND controllers plug into this interface and implement low-level routines for a given NAND controller.</p> <p>This layer implements basic functionality of a NAND Flash controller. It allows to send command and address to chip, drive CS (chip select line), as well as read/write to the selected NAND chip. This layer is independent of NAND chip devices actually connected to the controller.</p> </li> <li>NAND chip interface. <p>Provides basic operations like read page, program page, erase block. Currently three generic classes of drivers are available, which provide support for the following chips:</p> <ul> <li>large page</li> <li>small page</li> <li>ONFI-compliant</li> </ul> <p>This layer implements basic operations to be performed on a NAND chip, like read, program, erase, get status etc. Since these operations use specific commands (depending on the vendor), each chip has potentially its own implementation of the commands set.</p> <p>The framework is extensible so it is also possible to create a custom command set for a non standard chip support.</p> </li> <li>NANDbus. <p>This layer is responsible for enumerating NAND chips in the system and establishing the hierarchy between chips and their supervising controllers.</p> <p>Its main purpose is detecting type of NAND chips connected to a given chip select (CS line). It also allows manages locking access to the NAND controller. NANDbus passes requests from an active chip to the chip controller.</p> </li> <li>NAND character / GEOM device. <p>For each NAND chip found in a system a character and GEOM devices are created which allows to read / write directly to a device, as well as perform other specific operations (like via ioctl).</p> <p>There are two GEOM devices created for each NAND chip:</p> <ul> <li>raw device</li> <li>normal device</li> </ul> <p>Raw device allows to bypass ECC checking when reading/writing to it, while normal device always uses ECC algorithm to validate the read data.</p> <p>NAND character devices will be created for each NAND chip detected while probing the NAND controller.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>libnandfs(3), gnand(4), nandsim(4), nandfs(5), makefs(8), mount_nandfs(8), nandfs(8), nandsim(8), nandtool(8), newfs_nandfs(8), umount_nandfs(8)</p> <h2>STANDARDS</h2>
<p>Open NAND Flash Interface Working Group (<var>ONFI</var>).</p> <h2>HISTORY</h2>
<p>The <code>nand</code> framework support first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>nand</code> framework was designed and developed by Grzegorz Bernacki. This manual page was written by Rafal Jaworowski.</p>
