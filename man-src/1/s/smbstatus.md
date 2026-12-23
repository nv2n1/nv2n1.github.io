---

title: "smbstatus(1)"
name: "smbstatus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smbstatus/"
description: "smbstatus – report on current Samba connections"
---

<p>smbstatus – report on current Samba connections</p> <h2>SYNOPSIS</h2>
<pre><code>smbstatus [-p|--processes] [-v|--verbose] [-L|--locks]
    [-S|--shares] [-N|--notify] [-u|--user=STRING] [-b|--brief] [-P|--profile]
    [-R|--profile-rates] [-B|--byterange] [-n|--numeric] [-f|--fast] [-j|--json]
    [--resolve-uids] [-?|--help] [--usage] [-d|--debuglevel=DEBUGLEVEL]
    [--debug-stdout] [--configfile=CONFIGFILE] [--option=name=value]
    [-l|--log-basename=LOGFILEBASE] [--leak-report] [--leak-report-full]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>smbstatus is a very simple program to list the current Samba connections.</p> <h2>OPTIONS</h2>
<p>-P|--profile</p>
<p>If samba has been compiled with the profiling option, print only the contents of the profiling shared memory area.</p>
<p>-R|--profile-rates</p>
<p>If samba has been compiled with the profiling option, print the contents of the profiling shared memory area and the call rates.</p>
<p>-b|--brief</p>
<p>gives brief output.</p>
<p>-v|--verbose</p>
<p>gives verbose output.</p>
<p>-L|--locks</p>
<p>causes smbstatus to only list locks.</p>
<p>-B|--byterange</p>
<p>causes smbstatus to include byte range locks.</p>
<p>-p|--processes</p>
<p>print a list of <b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) processes and exit. Useful for scripting.</p>
<p>-S|--shares</p>
<p>causes smbstatus to only list shares.</p>
<p>-N|--notify</p>
<p>causes smbstatus to display registered file notifications</p>
<p>-f|--fast</p>
<p>causes smbstatus to not check if the status data is valid by checking if the processes that the status data refer to all still exist. This speeds up execution on busy systems and clusters but might display stale data of processes that died without cleaning up properly.</p>
<p>-u|--user=&lt;username&gt;</p>
<p>selects information relevant to <i>username</i> only.</p>
<p>-n|--numeric</p>
<p>causes smbstatus to display numeric UIDs and GIDs instead of resolving them to names.</p>
<p>-j|--json</p>
<p>Output more detailed information in JSON format instead of human readable. The output has the following format:</p> <pre>{
  &quot;timestamp&quot;: &quot;2022-04-15T18:25:15.364891+0200&quot;,
  &quot;version&quot;: &quot;4.17.0pre1-GIT-a0f12b9c80b&quot;,
  &quot;smb_conf&quot;: &quot;/opt/samba/etc/smb.conf&quot;,
  &quot;sessions&quot;: {
    &quot;3639217376&quot;: {
      &quot;session_id&quot;: &quot;3639217376&quot;,
      &quot;server_id&quot;: {
        &quot;pid&quot;: &quot;69650&quot;,
        &quot;task_id&quot;: &quot;0&quot;,
        &quot;vnn&quot;: &quot;4294967295&quot;,
        &quot;unique_id&quot;: &quot;10756714984493602300&quot;
      },
      &quot;uid&quot;: 1000,
      &quot;gid&quot;: 1000,
      &quot;username&quot;: &quot;johndoe&quot;,
      &quot;groupname&quot;: &quot;johndoe&quot;,
      &quot;remote_machine&quot;: &quot;127.0.0.1&quot;,
      &quot;hostname&quot;: &quot;ipv4:127.0.0.1:59944&quot;,
      &quot;session_dialect&quot;: &quot;SMB3_11&quot;,
      &quot;encryption&quot;: {
        &quot;cipher&quot;: &quot;&quot;,
        &quot;degree&quot;: &quot;none&quot;
      },
      &quot;signing&quot;: {
        &quot;cipher&quot;: &quot;AES-128-GMAC&quot;,
        &quot;degree&quot;: &quot;partial&quot;
      }
    }
  },
  &quot;tcons&quot;: {
    &quot;3813255619&quot;: {
      &quot;service&quot;: &quot;sharename&quot;,
      &quot;server_id&quot;: {
        &quot;pid&quot;: &quot;69650&quot;,
        &quot;task_id&quot;: &quot;0&quot;,
        &quot;vnn&quot;: &quot;4294967295&quot;,
        &quot;unique_id&quot;: &quot;10756714984493602300&quot;
      },
      &quot;tcon_id&quot;: &quot;3813255619&quot;,
      &quot;session_id&quot;: &quot;3639217376&quot;,
      &quot;machine&quot;: &quot;127.0.0.1&quot;,
      &quot;connected_at&quot;: &quot;2022-04-15T17:30:37+0200&quot;,
      &quot;encryption&quot;: {
        &quot;cipher&quot;: &quot;AES-128-GMAC&quot;,
        &quot;degree&quot;: &quot;full&quot;
      },
      &quot;signing&quot;: {
        &quot;cipher&quot;: &quot;&quot;,
        &quot;degree&quot;: &quot;none&quot;
      }
    }
  },
  &quot;open_files&quot;: {
    &quot;/home/johndoe/testfolder/sample&quot;: {
      &quot;service_path&quot;: &quot;/home/johndoe/testfolder&quot;,
      &quot;filename&quot;: &quot;sample&quot;,
      &quot;fileid&quot;: {
        &quot;devid&quot;: 59,
        &quot;inode&quot;: 11404245,
        &quot;extid&quot;: 0
      },
      &quot;num_pending_deletes&quot;: 0,
      &quot;opens&quot;: {
        &quot;56839/2&quot;: {
          &quot;server_id&quot;: {
            &quot;pid&quot;: &quot;69650&quot;,
            &quot;task_id&quot;: &quot;0&quot;,
            &quot;vnn&quot;: &quot;4294967295&quot;,
            &quot;unique_id&quot;: &quot;10756714984493602300&quot;
          },
          &quot;uid&quot;: 1000,
          &quot;share_file_id&quot;: 2,
          &quot;sharemode&quot;: {
            &quot;hex&quot;: &quot;0x00000003&quot;,
            &quot;NONE&quot;: false,
            &quot;READ&quot;: true,
            &quot;WRITE&quot;: true,
            &quot;DELETE&quot;: false,
            &quot;text&quot;: &quot;RW&quot;
          },
          &quot;access_mask&quot;: {
            &quot;hex&quot;: &quot;0x00000003&quot;,
            &quot;READ_DATA&quot;: true,
            &quot;WRITE_DATA&quot;: true,
            &quot;APPEND_DATA&quot;: false,
            &quot;READ_EA&quot;: false,
            &quot;WRITE_EA&quot;: false,
            &quot;EXECUTE&quot;: false,
            &quot;READ_ATTRIBUTES&quot;: false,
            &quot;WRITE_ATTRIBUTES&quot;: false,
            &quot;DELETE_CHILD&quot;: false,
            &quot;DELETE&quot;: false,
            &quot;READ_CONTROL&quot;: false,
            &quot;WRITE_DAC&quot;: false,
            &quot;SYNCHRONIZE&quot;: false,
            &quot;ACCESS_SYSTEM_SECURITY&quot;: false,
            &quot;text&quot;: &quot;RW&quot;
          },
          &quot;caching&quot;: {
            &quot;READ&quot;: false,
            &quot;WRITE&quot;: false,
            &quot;HANDLE&quot;: false,
            &quot;hex&quot;: &quot;0x00000000&quot;,
            &quot;text&quot;: &quot;&quot;
          },
          &quot;oplock&quot;: {},
          &quot;lease&quot;: {},
          &quot;opened_at&quot;: &quot;2022-04-15T17:30:38+0200&quot;
        }
      }
    }
  }
}</pre> <p>If oplocks are used:</p>
 <pre>          &quot;oplock&quot;: {
            &quot;EXCLUSIVE&quot;: false,
            &quot;BATCH&quot;: false,
            &quot;LEVEL_II&quot;: true,
            &quot;LEASE&quot;: false,
            &quot;text&quot;: &quot;LEVEL_II&quot;
          }</pre> <p>If leases are used:</p>
 <pre>          &quot;lease&quot;: {
            &quot;lease_key&quot;: &quot;29316055-f55c-de10-c813-af7bf5a430bb&quot;,
            &quot;hex&quot;: &quot;0x00000005&quot;,
            &quot;READ&quot;: true,
            &quot;WRITE&quot;: true,
            &quot;HANDLE&quot;: false,
            &quot;text&quot;: &quot;RW&quot;
          }</pre> <p>With byte-range locks (-B, --byterange):</p>
 <pre>  &quot;byte_range_locks&quot;: {
    &quot;/home/johndoe/testfolder/sample&quot;: {
      &quot;fileid&quot;: {
        &quot;devid&quot;: 59,
        &quot;inode&quot;: 11404245,
        &quot;extid&quot;: 0
      },
      &quot;file_name&quot;: &quot;sample&quot;,
      &quot;share_path&quot;: &quot;/home/johndoe/testfolder&quot;,
      &quot;locks&quot;: [
        {
          &quot;server_id&quot;: {
            &quot;pid&quot;: &quot;69650&quot;,
            &quot;task_id&quot;: &quot;0&quot;,
            &quot;vnn&quot;: &quot;4294967295&quot;,
            &quot;unique_id&quot;: &quot;10756714984493602300&quot;
          },
          &quot;type&quot;: &quot;R&quot;,
          &quot;flavour&quot;: &quot;Posix&quot;,
          &quot;start&quot;: 0,
          &quot;size&quot;: 16
        }
      ]
    }</pre> <p>With notifies (-N, --notify):</p>
 <pre>  &quot;notify&quot;: {
    &quot;77247&quot;: {
      &quot;server_id&quot;: {
        &quot;pid&quot;: &quot;69650&quot;,
        &quot;task_id&quot;: &quot;0&quot;,
        &quot;vnn&quot;: &quot;4294967295&quot;,
        &quot;unique_id&quot;: &quot;10756714984493602300&quot;
      },
      &quot;path&quot;: &quot;/home/johndoe/testfolder/testdir&quot;,
      &quot;filter&quot;: 4095,
      &quot;subdir_filter&quot;: 4095,
      &quot;creation_time&quot;: &quot;1970-01-01T01:00:14.326582+01:00&quot;
    }
  }</pre> <p>For profiling (-P, --profile):</p>
 <pre>{
  &quot;timestamp&quot;: &quot;2022-04-15T18:40:43.112216+0200&quot;,
  &quot;version&quot;: &quot;4.17.0pre1-GIT-a0f12b9c80b&quot;,
  &quot;smb_conf&quot;: &quot;/opt/samba/etc/smb.conf&quot;,
  &quot;SMBD loop&quot;: {
    &quot;connect&quot;: {
      &quot;count&quot;: 2
    },
    &quot;disconnect&quot;: {
      &quot;count&quot;: 1
    },
    ...
  },
  &quot;System Calls&quot;: {
    &quot;syscall_opendir&quot;: {
      &quot;count&quot;: 0,
      &quot;time&quot;: 0
    },
    ...
  },
  &quot;ACL Calls&quot;: {
    &quot;get_nt_acl&quot;: {
      &quot;count&quot;: 0,
      &quot;time&quot;: 0
    },
    ...
  },
  &quot;Stat Cache&quot;: {
    &quot;statcache_lookups&quot;: {
      &quot;count&quot;: 2
    },
    ...
  },
  &quot;SMB Calls&quot;: {
    &quot;SMBmkdir&quot;: {
      &quot;count&quot;: 0,
      &quot;time&quot;: 0
    },
    ...
  },
  &quot;Trans2 Calls&quot;: {
    &quot;Trans2_open&quot;: {
      &quot;count&quot;: 0,
      &quot;time&quot;: 0
    },
    ...
  },
  &quot;NT Transact Calls&quot;: {
    &quot;NT_transact_create&quot;: {
      &quot;count&quot;: 0,
      &quot;time&quot;: 0
    },
    ...
  },
  &quot;SMB2 Calls&quot;: {
    &quot;smb2_negprot&quot;: {
      &quot;count&quot;: 2,
      &quot;time&quot;: 3060,
      &quot;idle&quot;: 0,
      &quot;inbytes&quot;: 452,
      &quot;outbytes&quot;: 568
    },
    ...
  }
}</pre>  <p>-?|--help</p>
<p>Print a summary of command line options.</p>
<p>--usage</p>
<p>Display brief usage message.</p>
<p>-d|--debuglevel=level</p>
<p><i>level</i> is an integer from 0 to 10. The default value if this parameter is not specified is 1 for client applications.</p><p>The higher this value, the more detail will be logged to the log files about the activities of the server. At level 0, only critical errors and serious warnings will be logged. Level 1 is a reasonable level for day-to-day running - it generates a small amount of information about operations carried out.</p>
<p>Levels above 1 will generate considerable amounts of log data, and should only be used when investigating a problem. Levels above 3 are designed for use only by developers and generate HUGE amounts of log data, most of which is extremely cryptic.</p>
<p>Note that specifying this parameter here will override the <b>log level</b> parameter in the /etc/samba/smb.conf file.</p> <p>--debug-stdout</p>
<p>This will redirect debug output to STDOUT. By default all clients are logging to STDERR.</p>
<p>--configfile=&lt;configuration file&gt;</p>
<p>The file specified contains the configuration details required by the client. The information in this file can be general for client and server or only provide client specific like options such as <b>client smb encrypt</b>. See /etc/samba/smb.conf for more information. The default configuration file name is determined at compile time.</p>
<p>--option=&lt;name&gt;=&lt;value&gt;</p>
<p>Set the <b>smb.conf</b>(5) option &quot;&lt;name&gt;&quot; to value &quot;&lt;value&gt;&quot; from the command line. This overrides compiled-in defaults and options read from the configuration file. If a name or a value includes a space, wrap whole --option=name=value into quotes.</p>
<p>-l|--log-basename=logdirectory</p>
<p>Base directory name for log/debug files. The extension <b>&quot;.progname&quot;</b> will be appended (e.g. log.smbclient, log.smbd, etc...). The log file is never removed by the client.</p>
<p>--leak-report</p>
<p>Enable talloc leak reporting on exit.</p>
<p>--leak-report-full</p>
<p>Enable full talloc leak reporting on exit.</p>
<p>-V|--version</p>
<p>Prints the program version number.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) and <b>smb.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
