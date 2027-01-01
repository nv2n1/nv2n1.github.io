---
title: "luksmeta(8)"
name: "luksmeta"
section: "8"
letter: "l"
url: "/docs/linux/man/8-luksmeta/"
description: "luksmeta – Utility for storing metadata in a LUKSv1 header"
---

<p>luksmeta – Utility for storing metadata in a LUKSv1 header</p> <h2>SYNOPSIS</h2>
<p>luksmeta test -d DEVICE</p><p>luksmeta nuke -d DEVICE [-f]</p><p>luksmeta init -d DEVICE [-f] [-n]</p><p>luksmeta show -d DEVICE [-s SLOT]</p><p>luksmeta save -d DEVICE [-s SLOT] -u UUID &lt; DATA</p><p>luksmeta load -d DEVICE -s SLOT [-u UUID] &gt; DATA</p><p>luksmeta wipe -d DEVICE -s SLOT [-u UUID] [-f]</p><h2>OVERVIEW</h2>
<p>The <b>luksmeta</b> utility enables an administrator to store metadata in the gap between the end of the LUKSv1 header and the start of the encrypted data. This is useful for storing data that is available before the volume is unlocked, usually for use during the volume unlock process.</p>
<p>The metadata is stored in a series of UUID-typed slots, allowing multiple blocks of metadata. Although the <b>luksmeta</b> slots are inspired by the LUKS slots, they are functionally independent and share only a casual relationship. Slots merely provide a hint that a given chunk of metadata is associated with a specific LUKSv1 password (in a slot with the same number). However, <b>luksmeta</b> itself is indifferent to the relationship between a LUKSv1 slot and the correspondly numbered <b>luksmeta</b> slot, with one exception (detailed below).</p>
<p>After a LUKSv1 volume is initialized using <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), it must also be initialized for metadata storage by <b>luksmeta init</b>. Once this is complete, the device is ready to store medata.</p>
<p>Data can be written to a slot using <b>luksmeta save</b> or read from a slot using <b>luksmeta load</b>. You can also erase the data in an existing slot using <b>luksmeta wipe</b> or query the slots using <b>luksmeta show</b>.</p> <h2>UUID GENERATION</h2>
<p>It is often presumed that saving metadata to a slot requires a specific UUID or that there is an official registry of UUID types. This is incorrect.</p>
<p>UUID stands for Universally Unique IDentifier. UUIDs are a standardized, widely-used data type used for identification without a central registry. For the relevant standards, see ISO 9834-8:2005 and RFC 4122.</p>
<p>UUIDs are large enough that collision is practically impossible. So if your application wants to store data in a <b>luksmeta</b> slot, just generate your own UUID and use it consistently to refer to your type of data. If you have multiple types of data, feel free to generate multiple UUIDs.</p>
<p>The easiest way to generate a UUID is to use <b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1). However, any compliant UUID generator will suffice.</p> <h2>INITIALIZATION</h2>
<p>Before reading or writing metadata, the LUKSv1 block device must be initialized for metadata storage. Three commands help with this process: <b>luksmeta test</b>, <b>luksmeta nuke</b> and <b>luksmeta init</b>.</p>
<p>The <b>luksmeta test</b> command simply checks an existing block device to see if it is initialized for metadata storage. This command does not provide any output, so be sure to check its return code (see below).</p>
<p>The <b>luksmeta nuke</b> command will zero (erase) the entire LUKSv1 header gap. Since this operation is destructive, user confirmation will be required before clearing the gap unless the <b>-f</b> option is supplied.</p>
<p>The <b>luksmeta init</b> command initializes the LUKSv1 block device for metadata storage. This process will wipe out any data in the LUKSv1 header gap. For this reason, this command will require user confirmation before any data is written unless the <b>-f</b> option is supplied. Note that this command succeeds without any modification if the device is already initialized. If you would like to force the creation of clean initialization state, you can specify the <b>-n</b> option to nuke the LUKSv1 header gap before initialization (but after user confirmation).</p> <h2>METADATA STATE</h2>
<p>The <b>luksmeta show</b> command displays the current state of slots on the LUKSv1 block device. If no slot is specified, it prints a table consisting of the slot number, the corresponding LUKSv1 slot state and the UUID of the data stored in the <b>luksmeta</b> slot (or &quot;empty&quot; if no data is stored). If a slot is specified, this command simply prints out the UUID of the data in the slot. If the slot does not contain data, it prints nothing.</p> <h2>MANAGING METADATA</h2>
<p>Managing the metadata in the slots is performed with three commands: <b>luksmeta save</b>, <b>luksmeta load</b> and <b>luksmeta wipe</b>. These commands write metadata to a slot, read metadata from a slot and erase metadata in a slot, respectively.</p>
<p>The <b>luksmeta save</b> command reads metadata on standard input and writes it to the specified slot using the specified UUID. If no slot is specified, <b>luksmeta</b> will search for the first slot number for which the LUKSv1 slot is inactive and the <b>luksmeta</b> slot is empty. This represents the only official correlation between LUKSv1 slots and <b>luksmeta</b> slots. In this case, the metadata is written to the first applicable slot using the specified UUID and the slot number is printed to standard output. In either case, this command will never overwrite existing data. To replace data in a slot you will need to execute <b>luksmeta wipe</b> before <b>luksmeta save</b>.</p>
<p>The <b>luksmeta load</b> command reads data from the specified slot and writes it to standard output. If a UUID is specified, the command will verify that the UUID associated with the metadata in the slot matches the specified UUID. This type check helps to ensure that you always receive the type of data you are expecting as output. If the UUIDs do not match, the command will fail.</p>
<p>The <b>luksmeta wipe</b> command erases the data from the given slot. If a UUID is specified, the command will verify that the UUID associated with the metadata in the slot matches the specified UUID. This type check helps to ensure that you only erase the data you intended to erase. Because this is a destructive operation, this command will require user confirmation before any data is erased, unless the <b>-f</b> option is supplied. Note that this command succeeds if you attempt to wipe a slot that is already empty.</p> <h2>CAVEATS</h2>
<p>The amount of storage in the LUKSv1 header gap is extremely limited. It also varies based upon the configuration used by LUKSv1 at device initialization time. In some LUKSv1 configurations, there is not even enough space for all the metadata slots even at the smallest possible slot size.</p>
<p>During the design of this utility, we considered it likely that users would want to reduce the number of usable slots in exchange for more storage space in the slots used. In order to provide this flexibility, the amount of storage available per-slot is dynamic. Put simply, slots are not a fixed size. This means that it is possible (and even somewhat likely) to encounter an error during <b>luksmeta save</b> indicating that there is insufficient space.</p>
<p>This error is not a programming bug. If you encounter this error it likely means that either all space is being consumed by the already-written slots or that the metadata you are attempting to write simply does not fit.</p>
<p>You can attempt to resolve this problem by calling <b>luksmeta wipe</b> on slots that are no longer in use. This will release the storage space for use by other slots. Note that <b>luksmeta</b> does not, however, currently perform defragmentation since the number of usable blocks is rather limited. You can attempt to manually get around this by extracting all slot data, wiping the slots and reloading them in order. However, this operation is potentially dangerous and should be undertaken with great care.</p> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEVICE</i>, <b>--device</b>=<i>DEVICE</i> : The device on which to perform the operation.</p>

<p>•<b>-s</b> <i>SLOT</i>, <b>--slot</b>=<i>SLOT</i> : The slot number on which to perform the operation.</p>

<p>•<b>-u</b> <i>UUID</i>, <b>--uuid</b>=<i>UUID</i> : The UUID to associate with the operation.</p>

<p>•<b>-f</b>, <b>--force</b> : Forcibly suppress all user prompting.</p> <h2>RETURN VALUES</h2>
<p>This command uses the return values as defined by <b>sysexits.h</b>. The following are general errors (and corresponding numeric exit codes) whose meaning is shared by all <b>luksmeta</b> commands:</p>

<p>•<b>EX_OK</b> (0): The operation was successful.</p>

<p>•<b>EX_USAGE</b> (64): The program was called with invalid parameters.</p>

<p>•<b>EX_DATAERR</b> (65): The specified UUID does not match the slot UUID.</p>

<p>•<b>EX_NOINPUT</b> (66): An error occurred while reading from standard input.</p>

<p>•<b>EX_OSERR</b> (71): An undefined operating system error occurred.</p>

<p>•<b>EX_OSFILE</b> (72): The device is not initialized or is corrupted.</p>

<p>•<b>EX_CANTCREAT</b> (73): There is insufficient space in LUKSv1 header.</p>

<p>•<b>EX_IOERR</b> (74): An IO error occurred when writing to the device.</p>

<p>•<b>EX_NOPERM</b> (77): The user did not grant permission during confirmation.</p>
<p>Additionally, <b>luksmeta save</b> will return <b>EX_UNAVAILABLE</b> when you attempt to save data into a slot that is already used. Likewise, <b>luksmeta load</b> will return <b>EX_UNAVAILABLE</b> when you attempt to read from an empty slot.</p> <h2>EXAMPLES</h2>
<p>Destroy all data (including LUKSMeta data) in the LUKSv1 header gap and initialize the gap for LUKSMeta storage:</p>
 <pre>$ luksmeta init -n -f -d /dev/sdz</pre> <p>If already initialized, do nothing. Otherwise, destroy all non-LUKSMeta data in the LUKSv1 header gap and initialize the gap for LUKSMeta storage:</p>
 <pre>$ luksmeta init -f -d /dev/sdz</pre> <p>Write some data to a slot:</p>
 <pre>$ UUID=*uuidgen*
$ echo $UUID
31c25e3b-b8e2-4eaa-a427-23aa882feef2
$ echo &quot;Hello, World&quot; | luksmeta save -d /dev/sdz -s 0 -u $UUID</pre> <p>Read the data back:</p>
 <pre>$ luksmeta load -d /dev/sdz -s 0 -u $UUID
Hello, World</pre> <p>Wipe the data from the slot:</p>
 <pre>$ luksmeta wipe -d /dev/sdz -s 0 -u $UUID</pre> <p>Erase all trace of LUKSMeta:</p>
 <pre>$ luksmeta nuke -f -d /dev/sdz</pre> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1)</p>
