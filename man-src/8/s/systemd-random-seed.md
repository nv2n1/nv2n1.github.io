---
title: "systemd-random-seed(8)"
name: "systemd-random-seed"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-random-seed/"
description: "systemd-random-seed.service, systemd-random-seed – Load and save the OS system random seed at boot and shutdown"
---

<p>systemd-random-seed.service, systemd-random-seed – Load and save the OS system random seed at boot and shutdown</p> <h2>SYNOPSIS</h2>
<p>systemd-random-seed.service</p><p>/usr/lib/systemd/systemd-random-seed</p><h2>DESCRIPTION</h2>
<p>systemd-random-seed.service is a service that loads an on-disk random seed into the kernel entropy pool during boot and saves it at shutdown. See <b><a href="/docs/linux/man/4-random/">random</a></b>(4) for details. By default, no entropy is credited when the random seed is written into the kernel entropy pool, but this may be changed with <i>$SYSTEMD_RANDOM_SEED_CREDIT</i>, see below. On disk the random seed is stored in /var/lib/systemd/random-seed.</p>
<p>Note that this service runs relatively late during the early boot phase, i.e. generally after the initrd phase has finished and the /var/ file system has been mounted. Many system services require entropy much earlier than this — this service is hence of limited use for complex system. It is recommended to use a boot loader that can pass an initial random seed to the kernel to ensure that entropy is available from earliest boot on, for example <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), with its <b>bootctl random-seed</b> functionality.</p>
<p>When loading the random seed from disk, the file is immediately updated with a new seed retrieved from the kernel, in order to ensure no two boots operate with the same random seed. This new seed is retrieved synchronously from the kernel, which means the service will not complete start-up until the random pool is fully initialized. On entropy-starved systems this may take a while. This functionality is intended to be used as synchronization point for ordering services that require an initialized entropy pool to function securely (i.e. services that access /dev/urandom without any further precautions).</p>
<p>Care should be taken when creating OS images that are replicated to multiple systems: if the random seed file is included unmodified each system will initialize its entropy pool with the same data, and thus — if otherwise entropy-starved — generate the same or at least guessable random seed streams. As a safety precaution crediting entropy is thus disabled by default. It is recommended to remove the random seed from OS images intended for replication on multiple systems, in which case it is safe to enable entropy crediting, see below. Also see <b>Safely Building Images</b>[1].</p>
<p>See <b>Random Seeds</b>[2] for further information.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_RANDOM_SEED_CREDIT</i></p>
<p>By default, systemd-random-seed.service does not credit any entropy when loading the random seed. With this option this behaviour may be changed: it either takes a boolean parameter or the special string &quot;force&quot;. Defaults to false, in which case no entropy is credited. If true, entropy is credited if the random seed file and system state pass various superficial concisistency checks. If set to &quot;force&quot; entropy is credited, regardless of these checks, as long as the random seed file exists.</p><p>Added in version 243.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/4-random/">random</a></b>(4), <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), <b>systemd-stub</b>(7), <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1), <b>systemd-boot-random-seed.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Safely Building Images</dd>
</dl>
<p>https://systemd.io/BUILDING_IMAGES</p>
<dl> 
<dt> 2.</dt> 
<dd>Random Seeds</dd>
</dl>
<p>https://systemd.io/RANDOM_SEEDS</p>
