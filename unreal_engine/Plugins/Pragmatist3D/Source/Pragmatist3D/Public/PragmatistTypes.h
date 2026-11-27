#pragma once

#include "CoreMinimal.h"
#include "Engine/DataTable.h"
#include "PragmatistTypes.generated.h"

/** Matches unreal_engine/DT_EntitiesKinematics.csv (1.0 m = 100.0 UE5 cm) */
USTRUCT(BlueprintType)
struct FPragmatistEntityRow : public FTableRowBase
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	FString DisplayName;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	FString Role;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float CapsuleHalfHeight_cm = 90.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float CapsuleRadius_cm = 36.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float Mass_kg = 75.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float WalkSpeed_cm_s = 520.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float SprintSpeed_cm_s = 860.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Kinematics")
	float ElevationY_cm = 0.0f;
};

/** Matches unreal_engine/DT_SpinPolarities.csv */
USTRUCT(BlueprintType)
struct FPragmatistSpinRow : public FTableRowBase
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	FString DisplayName;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	FString Omega_rad_s;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	float TangentialSpeed_cm_s = 0.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	float DeltaP_Pa = 0.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	float KarmanFreq_Hz = 6.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	FString PrimaryHex = TEXT("#94A3B8");

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Spin")
	FString Effect;
};

/** Matches unreal_engine/DT_WeaponsCatalysts.csv */
USTRUCT(BlueprintType)
struct FPragmatistActionRow : public FTableRowBase
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	FString ID;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	FString Category;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	FString DisplayName;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	float MP_Cost = 0.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	float Force_N = 0.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	float Temp_K = 293.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	float Acoustic_dB = 70.0f;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	FString SpinPolarity = TEXT("0-Spin");

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Pragmatist|Combat")
	bool bIsChemicalAgent = false;
};
