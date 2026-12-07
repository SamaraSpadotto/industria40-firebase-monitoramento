package com.example.nxtcontrole

import android.annotation.SuppressLint
import android.content.res.ColorStateList
import android.graphics.Color
import android.os.Bundle
import android.view.MotionEvent
import android.view.View
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.database.DataSnapshot
import com.google.firebase.database.DatabaseError
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.database.ValueEventListener

class MainActivity : AppCompatActivity() {
    private lateinit var database: DatabaseReference

    @SuppressLint("ClickableViewAccessibility")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        database = FirebaseDatabase.getInstance().reference

        val btnSubir = findViewById<Button>(R.id.btnSubir)
        val btnDescer = findViewById<Button>(R.id.btnDescer)
        val btnVoltar = findViewById<Button>(R.id.btnVoltar)

        // Elementos do indicador de status da tela
        val tvStatusConexao = findViewById<TextView>(R.id.tvStatusConexao)
        val viewStatusDot = findViewById<View>(R.id.viewStatusDot)

        // Ação do botão Voltar (encerra esta tela e volta para o MenuActivity)
        btnVoltar.setOnClickListener {
            finish()
        }

        // Escuta em tempo real a variável 'status_robo' no Firebase
        database.child("status_robo").addValueEventListener(object : ValueEventListener {
            override fun onDataChange(snapshot: DataSnapshot) {
                val status = snapshot.getValue(String::class.java)

                if (status == "conectado") {
                    // Muda para Verde
                    tvStatusConexao.text = "Conectado"
                    tvStatusConexao.setTextColor(Color.parseColor("#2E7D32")) // Texto verde escuro
                    viewStatusDot.backgroundTintList = ColorStateList.valueOf(Color.parseColor("#4CAF50")) // Bolinha verde
                } else {
                    // Mantém/Muda para Vermelho Escuro (Vinho)
                    tvStatusConexao.text = "Desconectado"
                    tvStatusConexao.setTextColor(Color.parseColor("#470D0C")) // Texto vinho
                    viewStatusDot.backgroundTintList = ColorStateList.valueOf(Color.parseColor("#B71C1C")) // Bolinha vinho/vermelha
                }
            }

            override fun onCancelled(error: DatabaseError) {
                // Em caso de erro de leitura do banco
                tvStatusConexao.text = "Erro"
            }
        })

        // Botão de Subir
        btnSubir.setOnTouchListener { _, event ->
            when (event.action) {
                MotionEvent.ACTION_DOWN -> {
                    database.child("comando_app").setValue("subir")
                    true
                }
                MotionEvent.ACTION_UP -> {
                    database.child("comando_app").setValue("parar")
                    true
                }
                else -> false
            }
        }

        // Botão de Descer
        btnDescer.setOnTouchListener { _, event ->
            when (event.action) {
                MotionEvent.ACTION_DOWN -> {
                    database.child("comando_app").setValue("descer")
                    true
                }
                MotionEvent.ACTION_UP -> {
                    database.child("comando_app").setValue("parar")
                    true
                }
                else -> false
            }
        }
    }
}