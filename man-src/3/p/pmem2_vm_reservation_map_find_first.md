---
title: "pmem2_vm_reservation_map_find_first(3)"
name: "pmem2_vm_reservation_map_find_first"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmem2_vm_reservation_map_find_first/"
description: "pmem2_vm_reservation_map_find_first – search for the mapping located at the desirable location"
---

<p><b>pmem2_vm_reservation_map_find</b>(), <b>pmem2_vm_reservation_map_find_prev</b>(), <b>pmem2_vm_reservation_map_find_next</b>(), <b>pmem2_vm_reservation_map_find_first</b>() and <b>pmem2_vm_reservation_map_find_last</b>() - search for the mapping located at the desirable location</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmem2.h&gt;
struct pmem2_map;
struct pmem2_vm_reservation;
int pmem2_vm_reservation_map_find(struct pmem2_vm_reservation *rsv,
        size_t reserv_offset, size_t len, struct pmem2_map **map_ptr);
int pmem2_vm_reservation_map_find_prev(struct pmem2_vm_reservation *rsv,
        struct pmem2_map *map, struct pmem2_map **prev_map);
int pmem2_vm_reservation_map_find_next(struct pmem2_vm_reservation *rsv,
        struct pmem2_map *map, struct pmem2_map **next_map);
int pmem2_vm_reservation_map_find_first(struct pmem2_vm_reservation *rsv,
        struct pmem2_map **first_map);
int pmem2_vm_reservation_map_find_last(struct pmem2_vm_reservation *rsv,
        struct pmem2_map **last_map);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Mappings are inserted to the virtual memory reservation in the order of their virtual address space location. First mapping represents the earliest mapping in the virtual address space contained in a reservation, whereas the last mapping represents the last one.</p>
<p>The <b>pmem2_vm_reservation_map_find</b>() function searches for the earliest mapping, stored in the virtual memory reservation, intersecting with the interval defined by <i>reserv_offset</i> and <i>len</i> variables and returns it via <i>map_ptr</i> variable.</p>
<p><b>pmem2_vm_reservation_map_find_prev</b>() function searches for the map previous to the provided <i>map</i> and returns it via provided <i>prev_map</i> variable.</p>
<p><b>pmem2_vm_reservation_map_find_next</b>() function searches for the map next after the provided <i>map</i> and returns it via <i>next_map</i> variable.</p>
<p><b>pmem2_vm_reservation_map_find_first</b>() function searches for the first map in the reservation and returns it via provided <i>first_map</i> variable.</p>
<p><b>pmem2_vm_reservation_map_find_last</b>() function searches for the last map in the reservation and returns it via provided <i>last_map</i> variable. # RETURN VALUE #</p>
<p>The <b>pmem2_vm_reservation_map_find</b>(), <b>pmem2_vm_reservation_map_find_prev</b>(), <b>pmem2_vm_reservation_map_find_next</b>(), <b>pmem2_vm_reservation_map_find_first</b>() and <b>pmem2_vm_reservation_map_find_last</b>() return 0 on success or a negative error on failure.</p>
<p>It passes an address to the found mapping via user provided <i>map</i> pointer variable on success, otherwise it passes <i>NULL</i> value when no mapping was found.</p> <h2>ERRORS</h2>
<p>The <b>pmem2_vm_reservation_map_find</b>(), <b>pmem2_vm_reservation_map_find_prev</b>(), <b>pmem2_vm_reservation_map_find_next</b>(), <b>pmem2_vm_reservation_map_find_first</b>() and <b>pmem2_vm_reservation_map_find_last</b>() can fail with the following errors:</p>
<dl> 
<dt>•</dt> 
<dd><b>PMEM2_E_MAPPING_NOT_FOUND</b> - no mapping found at the desirable location of the reservation</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libpmem2</b>(7), and <b>&lt;https://pmem.io&gt;</b></p>
