---
title: "zomg(1)"
name: "zomg"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zomg/"
description: "zomg – libre.fm submission and radio client"
---

<p>zomg – libre.fm submission and radio client</p> <h2>SYNOPSIS</h2>
<p>zomg [-n] [-z] [musicfile-or-dir...]</p><p>zomg -r [libre.fm url]</p><h2>DESCRIPTION</h2>
<p>For each file given on the command line, <b>zomg</b> will attempt to play the track then submit the requisite metadata to your last.fm profile, libre.fm profile, or any combination of servers you have configured in ~/.zomg/conf .</p>
<p>If it fails to get a success response or if <b>-n</b> is used, <b>zomg</b> will stop attempting to make outbound TCP connections, and will cache played tracks until <b>zomg</b> is next invoked, at which point it will attempt to flush the cache (thereby submitting all tracks to the servers). Independent caches are maintained per-service.</p>
<p><b>zomg</b> will recurse through each directory given on the command line and add playable files within to its internal playlist. You may intersperse directories and files as you wish.</p>
<p>If <b>-z</b> is used, <b>zomg</b> will shuffle the order that the tracks in the internal playlist (either passed on the command line without <b>-t</b> or within directories passed on the command line with <b>-t</b>) are played.</p>
<p>Finally, if <b>-r</b> is used, <b>zomg</b> will enter interactive radio mode. If a last.fm-style URL is passed to <b>zomg</b><b>-r</b>, it will tune to that station before presenting the user with its initial prompt.</p>
