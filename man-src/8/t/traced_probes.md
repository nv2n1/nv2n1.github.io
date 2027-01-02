---
title: "traced_probes(8)"
name: "traced_probes"
section: "8"
letter: "t"
url: "/docs/linux/man/8-traced_probes/"
description: "traced_probes – System & OS Probes"
---

<p>traced_probes – System &amp; OS Probes</p> <h2>DESCRIPTION</h2>
<p>traced_probes is a specialized daemon that acts as a privileged Producer in the Perfetto architecture. While any application can act as a producer to contribute its own trace data, traced_probes is specifically responsible for collecting system-level and kernel-level data that typically requires elevated privileges.</p> <h2>Relationship with traced</h2>
<p>traced_probes is a client of the traced service. It connects to traced’s producer socket and registers a set of data sources. traced then sends requests to traced_probes to start or stop these data sources as part of a tracing session.</p>
<p>This separation of concerns is a key part of Perfetto’s design. traced is the central manager, while traced_probes is a specialized data provider. This decoupled architecture allows for multiple, independent producers and consumers to interact with the tracing system simultaneously without interfering with each other.</p> <h2>Security and Privileges</h2>
<p>traced_probes often needs to run with elevated privileges (e.g., root or system user on Android) to access kernel interfaces like debugfs or /proc. Separating these high-privilege probes into their own daemon is a key part of Perfetto’s security model. It ensures that only a minimal amount of code runs with high privileges, adhering to the principle of least privilege.</p> <h2>Configuration</h2>
<p>The data sources provided by traced_probes are configured within the main trace configuration protobuf that is sent to traced. For example, to enable ftrace, you would include an FtraceConfig within the DataSourceConfig for the linux.ftrace data source.</p> <h2>Data Sources</h2>
<p>traced_probes provides a wide range of data sources, collecting system-level and kernel-level data. The configuration for these data sources is specified in the data_sources section of the overall trace configuration. Each data source has its own configuration message within a data_source_config block.</p>
<p>Here is an example of the general structure:</p>
<dl> 
 
<dd> <pre>data_sources: {
    config {
        name: &quot;linux.ftrace&quot;
        ftrace_config {
            # ... ftrace-specific settings
        }
    }
}
data_sources: {
    config {
        name: &quot;linux.process_stats&quot;
        process_stats_config {
            # ... process_stats-specific settings
        }
    }
}
    </pre> </dd>
</dl>
<p>Below is a detailed list of the main data sources provided by traced_probes, separated by platform.</p> <h2>Linux Data Sources</h2>
<p>These data sources are available on Linux-based systems, including Android.</p>
<p>Here is an example of a trace config enabling several Linux data sources:</p>
<dl> 
 
<dd> <pre># Example of a trace config enabling several Linux data sources.
data_sources: {
    config {
        name: &quot;linux.ftrace&quot;
        ftrace_config {
          ftrace_events: &quot;sched/sched_switch&quot;
          ftrace_events: &quot;power/cpu_idle&quot;
        }
    }
}
data_sources: {
    config {
        name: &quot;linux.process_stats&quot;
        process_stats_config {
          scan_all_processes_on_start: <b>true</b>
          proc_stats_poll_ms: 1000
        }
    }
}
data_sources: {
    config {
        name: &quot;linux.sys_stats&quot;
        sys_stats_config {
          meminfo_period_ms: 1000
          vmstat_period_ms: 1000
        }
    }
}
    </pre> </dd>
</dl> <h3>linux.ftrace (Kernel Tracing)</h3>
<ul> <li><b>Description</b>: This is the primary data source for high-frequency kernel events. It enables and reads raw ftrace data from the Linux kernel’s ftrace interface, providing insights into process scheduling, system calls, interrupts, and other kernel activities.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.ftrace&quot;
    ftrace_config {
      ftrace_events: &quot;sched/sched_switch&quot;
      ftrace_events: &quot;power/cpu_idle&quot;
      ftrace_events: &quot;sched/sched_waking&quot;
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: Configured via FtraceConfig within the DataSourceConfig. Key options include:</dd>
</dl> <ul> <li>ftrace_events: List of ftrace events to enable (e.g., sched/sched_switch).</li> <li>atrace_categories, atrace_apps: For Android, enables userspace Atrace categories and apps.</li> <li>syscall_events: Specific syscalls to trace.</li> <li>enable_function_graph: Enables kernel function graph tracing.</li> <li>compact_sched: Enables compact encoding for scheduler events.</li> <li>symbolize_ksyms: Enables kernel symbolization.</li> <li>print_filter: Filters ftrace/print events based on content.</li>
</ul> <h3>linux.process_stats (Process and Thread Statistics)</h3>
<ul> <li><b>Description</b>: Collects detailed process and thread-level statistics from the /proc filesystem. It provides both a snapshot of the process tree and periodic memory/CPU counters.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.process_stats&quot;
    process_stats_config {
      scan_all_processes_on_start: <b>true</b>
      proc_stats_poll_ms: 1000
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: Configured via ProcessStatsConfig. Key options include:</dd>
</dl> <ul> <li>record_thread_names: Record thread names.</li> <li>scan_all_processes_on_start: Dump the entire process tree at the start.</li> <li>resolve_process_fds: Resolve file descriptor paths.</li> <li>scan_smaps_rollup: Read /proc/[pid]/smaps_rollup.</li> <li>record_process_age: Record process start time.</li> <li>record_process_runtime: Record user and kernel mode CPU times.</li> <li>record_process_dmabuf_rss: Record DMA buffer RSS.</li> <li>proc_stats_poll_ms: Polling interval for periodic stats.</li> <li>proc_stats_cache_ttl_ms: Time-to-live for cached stats.</li> <li>quirks: Special behaviors (e.g., DISABLE_ON_DEMAND).</li>
</ul> <h3>linux.sys_stats (System-Wide Statistics)</h3>
<ul> <li><b>Description</b>: Collects system-wide statistics by periodically polling various files in /proc and /sys.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.sys_stats&quot;
    sys_stats_config {
      meminfo_period_ms: 1000
      vmstat_period_ms: 1000
      stat_period_ms: 1000
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: Configured via SysStatsConfig. Allows fine-grained control over which counters to collect and their polling frequencies (e.g., meminfo_period_ms, vmstat_period_ms, stat_counters).</dd>
</dl> <h3>linux.sysfs_power (Power and Battery Information)</h3>
<ul> <li><b>Description</b>: Collects power and battery statistics using the Linux sysfs interface.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.sysfs_power&quot;
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: This data source does not have a specific configuration proto.</dd>
</dl> <h3>linux.inode_file_map (Inode to File Path Mapping)</h3>
<ul> <li><b>Description</b>: Maps inode numbers to file paths, which is useful for correlating I/O events with the files being accessed.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.inode_file_map&quot;
    inode_file_config {
      scan_interval_ms: 10000
      scan_delay_ms: 5000
      scan_batch_size: 1000
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: InodeFileConfig allows specifying scan_mount_points, mount_point_mapping (to remap scan roots), scan_interval_ms, scan_delay_ms, scan_batch_size, and do_not_scan.</dd>
</dl> <h3>metatrace (Perfetto Self-Tracing)</h3>
<ul> <li><b>Description</b>: A self-tracing data source that records events within Perfetto itself, useful for debugging and performance analysis of the tracing system.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;metatrace&quot;
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: No specific configuration in DataSourceConfig.</dd>
</dl> <h3>linux.system_info (System Information)</h3>
<ul> <li><b>Description</b>: Records general information about the system, such as CPU details and kernel version.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;linux.system_info&quot;
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: No specific configuration in DataSourceConfig.</dd>
</dl> <h2>Android Data Sources</h2>
<p>These data sources are available only on Android.</p>
<p>Here is an example of a trace config enabling several Android data sources:</p>
<dl> 
 
<dd> <pre># Example of a trace config enabling several Android data sources.
data_sources: {
    config {
        name: &quot;android.power&quot;
        android_power_config {
          battery_poll_ms: 1000
          battery_counters: BATTERY_COUNTER_CHARGE
          collect_power_rails: <b>true</b>
        }
    }
}
data_sources: {
    config {
        name: &quot;android.log&quot;
        android_log_config {
          log_ids: LID_DEFAULT
          log_ids: LID_SYSTEM
        }
    }
}
data_sources: {
    config {
        name: &quot;android.packages_list&quot;
    }
}
    </pre> </dd>
</dl> <h3>android.power (Power and Battery Information)</h3>
<ul> <li><b>Description</b>: Collects power and battery statistics using Android-specific HALs.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.power&quot;
    android_power_config {
      battery_poll_ms: 1000
      battery_counters: BATTERY_COUNTER_CHARGE
      battery_counters: BATTERY_COUNTER_CAPACITY_PERCENT
      collect_power_rails: <b>true</b>
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: AndroidPowerConfig allows enabling specific battery counters (battery_counters), power rails (collect_power_rails), energy estimation breakdown (collect_energy_estimation_breakdown), and entity state residency (collect_entity_state_residency).</dd>
</dl> <h3>android.log (Android Logcat)</h3>
<ul> <li><b>Description</b>: Streams log messages from Android’s logcat buffer into the trace.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.log&quot;
    android_log_config {
      log_ids: LID_DEFAULT
      log_ids: LID_SYSTEM
      min_prio: PRIO_INFO
      filter_tags: &quot;ActivityManager&quot;
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: AndroidLogConfig allows filtering by log IDs (log_ids) and tags (filter_tags), and setting a minimum priority (min_prio).</dd>
</dl> <h3>android.system_property (Android System Properties)</h3>
<ul> <li><b>Description</b>: Collects the state of Android system properties.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.system_property&quot;
    android_system_property_config {
      poll_ms: 1000
      property_name: &quot;debug.tracing.screen_state&quot;
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: AndroidSystemPropertyConfig allows specifying property_names to monitor and a poll_ms interval.</dd>
</dl> <h3>android.packages_list (Android Package Information)</h3>
<ul> <li><b>Description</b>: Dumps information about installed packages on Android.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.packages_list&quot;
    packages_list_config {
      package_name_filter: &quot;com.android.systemui&quot;
      package_name_filter: &quot;com.google.android.apps.nexuslauncher&quot;
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: PackagesListConfig allows filtering by package_name_filter and can be configured to only_write_on_cpu_use_every_ms (polling mode) or dump all at start.</dd>
</dl> <h3>android.game_interventions (Android Game Intervention List)</h3>
<ul> <li><b>Description</b>: Dumps the game intervention list from the package manager on Android.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.game_interventions&quot;
    android_game_intervention_list_config {
      package_name_filter: &quot;com.example.mygame&quot;
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: AndroidGameInterventionListConfig allows filtering by package_name_filter.</dd>
</dl> <h3>android.cpu.uid (Per-UID CPU Time)</h3>
<ul> <li><b>Description</b>: Collects per-UID CPU time from the kernel.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.cpu.uid&quot;
    cpu_per_uid_config {
      poll_ms: 1000
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: CpuPerUidConfig allows setting the poll_ms interval.</dd>
</dl> <h3>android.kernel_wakelocks (Kernel Wakelocks)</h3>
<ul> <li><b>Description</b>: Collects kernel wakelock information.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.kernel_wakelocks&quot;
    kernel_wakelocks_config {
      poll_ms: 1000
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: KernelWakelocksConfig allows setting the poll_ms interval.</dd>
</dl> <h3>android.polled_state (Android Initial Display State)</h3>
<ul> <li><b>Description</b>: Records the initial display state (e.g., screen on/off, brightness) on Android.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.polled_state&quot;
    android_polled_state_config {
      poll_ms: 500
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: AndroidPolledStateConfig allows setting a poll_ms interval.</dd>
</dl> <h3>android.statsd (Android StatsD Atoms)</h3>
<ul> <li><b>Description</b>: Collects StatsD atoms from the binder interface on Android.</li> <li><b>Configuration Example</b>:</li>
</ul> <dl> 
 
<dd> <pre>data_sources: {
  config {
    name: &quot;android.statsd&quot;
    statsd_tracing_config {
      pull_config {
        pull_atom_id: 10000 # Example pull atom
        pull_frequency_ms: 1000
      }
      push_atom_id: 10037 # Example push atom
    }
  }
}
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Configuration</b>: StatsdTracingConfig allows specifying pull_config (for pull atoms with frequency and packages) and push_atom_id (for push atoms).</dd>
</dl>
