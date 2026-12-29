package main

import (
	"bufio"
	"encoding/csv"
	"os"
	"strconv"
	"time"

	"github.com/brianvoe/gofakeit/v7"
)

func main() {
	n, _ := strconv.Atoi(os.Args[1])
	f := gofakeit.New(1)
	b := bufio.NewWriterSize(os.Stdout, 1<<16)
	w := csv.NewWriter(b)
	w.Write([]string{"id", "name", "email", "company", "city", "created"})
	from, to := time.Date(2024, 1, 1, 0, 0, 0, 0, time.UTC), time.Date(2025, 12, 31, 0, 0, 0, 0, time.UTC)
	for i := 0; i < n; i++ {
		w.Write([]string{f.UUID(), f.Name(), f.Email(), f.Company(), f.City(), f.DateRange(from, to).Format(time.DateTime)})
	}
	w.Flush()
	b.Flush()
}
